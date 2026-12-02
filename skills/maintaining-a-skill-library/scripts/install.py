#!/usr/bin/env python3
"""Install this skill pack for every agent on this machine by linking it into place.

  python3 install.py                        show what would change; touches nothing
  python3 install.py --apply                make the changes, backing up every file it replaces
  python3 install.py --uninstall [--apply]  remove what this pack installed

The pack stays where it is, under git; ~/.agents/ and each client link back to it, so an edit to the pack
takes effect everywhere at once. Skills and files the pack doesn't own are never touched, and machine
memory (~/.agents/memory) is never removed. Project-scoped skills (metadata scope: project) are linked
globally only when ~/.agents/global-skills.txt names them; setting-up-a-project links the rest into the
repos that use them.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

PACK = Path(__file__).resolve().parents[3]  # <pack>/skills/maintaining-a-skill-library/scripts/
HOME = Path.home()
AGENTS = HOME / ".agents"
HOOKS = AGENTS / "skills" / "enforcing-rules-in-code" / "scripts"
ROLES = PACK / "skills" / "running-role-pipeline" / "references"
PROMOTED = AGENTS / "global-skills.txt"  # this machine's stack skills to link globally, one name per line
PACK_CHECK = "sh skills/validating-skill-format/scripts/check-all.sh"
IMPORT_LINE = "@~/.agents/AGENTS.md\n"
STAMP = time.strftime("%Y%m%d-%H%M%S")


class Installer:
    def __init__(self, apply):
        self.apply = apply
        self.changes = 0

    def say(self, verb, text):
        print(f"{verb:9} {text}")

    def _ours(self, dst, src):
        return dst.is_symlink() and dst.resolve() == src.resolve()

    def link(self, dst, src):
        """Point dst at src. Never replaces a real file or a link to somewhere else."""
        if self._ours(dst, src):
            return
        if dst.is_symlink() or dst.exists():
            self.say("conflict", f"{dst} exists and isn't part of this pack; left alone")
            return
        self.say("link", f"{dst} -> {src}")
        self.changes += 1
        if self.apply:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.symlink_to(src)

    def replace_with_link(self, dst, src):
        """Like link, but backs up and replaces an existing file (used for each client's global instructions)."""
        if self._ours(dst, src):
            return
        if dst.is_symlink() or dst.exists():
            self.backup(dst)
            if self.apply:
                dst.unlink()
        self.link(dst, src)

    def unlink(self, dst, src):
        if self._ours(dst, src):
            self.say("remove", str(dst))
            self.changes += 1
            if self.apply:
                dst.unlink()

    def backup(self, path):
        copy = path.with_name(f"{path.name}.bak-{STAMP}")
        self.say("backup", f"{path} -> {copy.name}")
        if self.apply:
            shutil.copy2(path, copy, follow_symlinks=False)

    def write_json(self, path, data, why):
        old = json.loads(path.read_text()) if path.is_file() else None
        if old == data:
            return
        if old is not None:
            self.backup(path)
        self.say("write", f"{path} ({why})")
        self.changes += 1
        if self.apply:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=2) + "\n")


def template(name):
    return json.loads((PACK / "skills" / "enforcing-rules-in-code" / "assets" / name).read_text().replace("{{HOOKS}}", str(HOOKS)))


def project_scoped(skill):
    """True when the skill's frontmatter metadata has scope: project. setting-up-a-project links those per repo."""
    front = (skill / "SKILL.md").read_text(encoding="utf-8").split("\n---", 1)[0]
    return re.search(r"^\s+scope:\s*['\"]?project['\"]?\s*$", front, re.M) is not None


def promoted():
    """Stack skills this machine wants in every project: names in ~/.agents/global-skills.txt (# comments)."""
    if not PROMOTED.is_file():
        return set()
    return {line.split("#", 1)[0].strip() for line in PROMOTED.read_text(encoding="utf-8").splitlines()} - {""}


def pack_skills(global_only=True):
    skills = [s for s in sorted((PACK / "skills").iterdir()) if (s / "SKILL.md").is_file()]
    extra = promoted()
    everywhere = [s for s in skills if not project_scoped(s) or s.name in extra]
    return everywhere if global_only else [s for s in skills if s not in everywhere]


def pack_links():
    """(installed path, pack path) for everything ~/.agents/ links to."""
    links = [(AGENTS / "AGENTS.md", PACK / "AGENTS.md")]
    if (PACK / "SKILLS.md").is_file():  # the generated catalog that AGENTS.md points to
        links.append((AGENTS / "SKILLS.md", PACK / "SKILLS.md"))
    links += [(AGENTS / "skills" / s.name, s) for s in pack_skills()]
    return links


def claude_skills_dir():
    """~/.claude/skills when it's a separate folder (not a link to ~/.agents/skills), else None."""
    claude_skills = HOME / ".claude" / "skills"
    if (HOME / ".claude").is_dir() and claude_skills.resolve() != (AGENTS / "skills").resolve():
        return claude_skills
    return None


def client_links():
    links = []
    claude_skills = claude_skills_dir()
    if claude_skills:
        links += [(claude_skills / s.name, AGENTS / "skills" / s.name) for s in pack_skills()]
    for client in (".claude", ".cursor"):
        if (HOME / client).is_dir():
            links += [(HOME / client / "agents" / r.name, AGENTS / "skills" / "running-role-pipeline" / "references" / r.name)
                      for r in sorted(ROLES.glob("*-subagent.md"))]
    return links


def merge_claude_settings(settings, uninstall):
    hook = template("claude-code.json")
    merged = json.loads(json.dumps(settings))
    hooks = merged.setdefault("hooks", {})
    for event, entries in hook["hooks"].items():
        kept = [e for e in hooks.get(event, []) if str(HOOKS) not in json.dumps(e)]
        hooks[event] = kept if uninstall else kept + entries
        if not hooks[event]:
            del hooks[event]
    deny = [d for d in settings.get("permissions", {}).get("deny", []) if d not in hook["permissions"]["deny"]]
    if not uninstall:
        deny += hook["permissions"]["deny"]
    merged.setdefault("permissions", {})["deny"] = deny
    if not deny:
        del merged["permissions"]["deny"]
    for key in ("hooks", "permissions"):
        if not merged[key] and key not in settings:
            del merged[key]
    return merged


def merge_cursor_hooks(hooks, uninstall):
    merged = json.loads(json.dumps(hooks)) if hooks else {"version": 1, "hooks": {}}
    for event, entries in template("cursor-hooks.json")["hooks"].items():
        kept = [e for e in merged["hooks"].get(event, []) if str(HOOKS) not in json.dumps(e)]
        merged["hooks"][event] = kept if uninstall else kept + entries
        if not merged["hooks"][event]:
            del merged["hooks"][event]
    return merged


def pack_git_hooks(run):
    """Once the pack is a git repo, its pre-commit hook also runs check-all.sh, so a broken skill can't be committed."""
    if os.environ.get("AGENTS_SKIP_PACK_HOOKS"):  # set by install_test.py, so tests never change the real pack
        return
    if not (PACK / ".git").exists():
        print("note      the pack isn't a git repository yet; run `git init` in it, then run this again to add its"
              " pre-commit check")
        return
    hooks = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-path", "hooks"], cwd=PACK,
                           capture_output=True, text=True).stdout.strip()
    pre_commit = Path(hooks) / "pre-commit"
    if pre_commit.is_file() and "check-all.sh" in pre_commit.read_text():
        return
    run.say("hooks", f"{Path(hooks)} (git hooks, plus check-all.sh before every commit to the pack)")
    run.changes += 1
    if run.apply:
        script = PACK / "skills" / "enforcing-rules-in-code" / "scripts" / "install-git-hooks.sh"
        subprocess.run(["sh", str(script), "--check", PACK_CHECK], cwd=PACK, check=False)


def main(argv):
    apply, uninstall = "--apply" in argv, "--uninstall" in argv
    run = Installer(apply)
    print(f"{'Uninstalling' if uninstall else 'Installing'} the context pack from {PACK}" + ("" if apply else " (dry run)"))
    if not uninstall and ("backup" in str(PACK).lower() or "/tmp" in str(PACK)):
        print("note      the pack's current folder looks temporary; every link will point there. Move it somewhere permanent first.")
    if not uninstall and any(m in str(PACK) for m in ("Mobile Documents", "CloudDocs", "Dropbox", "OneDrive", "Google Drive")):
        print("note      the pack is in a synced folder; keep it downloaded (always available offline) so hooks never wait on a download.")

    links = pack_links() + client_links()
    for client, name in ((".codex", "AGENTS.md"), (".gemini", "GEMINI.md")):
        if (HOME / client).is_dir():
            links.append((HOME / client / name, AGENTS / "AGENTS.md"))

    claude_settings = HOME / ".claude" / "settings.json"
    cursor_hooks = HOME / ".cursor" / "hooks.json"
    # Project-scoped (stack) skills are never global; remove any global link an earlier install made.
    for skill in pack_skills(global_only=False):
        if claude_skills_dir():
            run.unlink(claude_skills_dir() / skill.name, AGENTS / "skills" / skill.name)
        run.unlink(AGENTS / "skills" / skill.name, skill)
    if uninstall:
        for dst, src in reversed(links):
            run.unlink(dst, src)
    else:
        for dst, src in links:
            if dst.name in ("AGENTS.md", "GEMINI.md") and dst.parent != AGENTS:
                run.replace_with_link(dst, src)
            else:
                run.link(dst, src)
        missing = [name for name in ("MEMORY.md", "LESSONS.md") if not (AGENTS / "memory" / name).exists()]
        if missing:
            run.say("create", f"{AGENTS / 'memory'}: {', '.join(missing)} (machine memory)")
            run.changes += 1
            if apply:
                script = PACK / "skills" / "recording-memory" / "scripts" / "init-memory.sh"
                subprocess.run(["sh", str(script), "--machine"], check=True, stdout=subprocess.DEVNULL)
        pack_git_hooks(run)

    if (HOME / ".claude").is_dir():
        claude_md = HOME / ".claude" / "CLAUDE.md"
        if not uninstall and (not claude_md.is_file() or claude_md.read_text() != IMPORT_LINE):
            if claude_md.exists():
                run.backup(claude_md)
            run.say("write", f"{claude_md} (import ~/.agents/AGENTS.md)")
            run.changes += 1
            if apply:
                claude_md.write_text(IMPORT_LINE)
        elif uninstall and claude_md.is_file() and claude_md.read_text() == IMPORT_LINE:
            print(f"note      {claude_md} still imports the pack; restore your previous file from its newest .bak copy")
        current = json.loads(claude_settings.read_text()) if claude_settings.is_file() else {}
        run.write_json(claude_settings, merge_claude_settings(current, uninstall), "policy and session hooks, secret-file deny rules")
    if (HOME / ".cursor").is_dir():
        current = json.loads(cursor_hooks.read_text()) if cursor_hooks.is_file() else None
        if current or not uninstall:
            run.write_json(cursor_hooks, merge_cursor_hooks(current, uninstall), "policy and session hook events")

    if not run.changes:
        print("nothing to change")
    elif not apply:
        print(f"\n{run.changes} change(s) planned. Run again with --apply to make them.")
    elif not uninstall:
        print("\nDone. Next: run `sh ~/.agents/skills/validating-skill-format/scripts/check-all.sh`, open each client and"
              " check its skill list, and run /setting-up-a-project in each repo you work in. That adds its state,"
              " its git hooks and any stack skills it uses.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

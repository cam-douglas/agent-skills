#!/usr/bin/env python3
"""Builds SKILLS.md, the catalog of every skill in the pack, from each skill's own SKILL.md and files.

  python3 skills_catalog.py <pack-root>           write <pack-root>/SKILLS.md
  python3 skills_catalog.py <pack-root> --check   exit 1 if SKILLS.md is missing or out of date

Never edit SKILLS.md by hand: change the skill, then run this. check-all.sh runs --check, so a stale catalog
fails the checks. Python 3.8+, standard library only.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "validating-skill-format" / "scripts"))
from check_skills import parse_frontmatter  # noqa: E402  (one parser, so the catalog reads what the validator checks)

COMMAND = "python3 skills/maintaining-a-skill-library/scripts/skills_catalog.py ."
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z(])")
SKIP = {"__pycache__", ".DS_Store"}

HEADER = f"""# SKILLS.md

The registry of every skill in this pack, for choosing the right one: what each does, when to use it and when not to, how to start it, and the files and other skills it works with.

It's generated from each skill's own `SKILL.md` and files by `{COMMAND}`. Never edit it by hand: change the skill, then run that command. `check-all.sh` fails while this file is out of date. Nothing loads it on every request; read it on demand.

## Selection rule

Before improvising a procedure, check whether a skill below covers it. Load the one skill whose "When to use" matches the task. If its "When not to use" names a sibling that fits better, use that one instead.

## Entry format

Each entry gives the skill's scope, purpose, when to use it, when not to, how to start it, any constraints, its bundled files, and the other skills it works with.
"""

SECTIONS = [
    ("global", "Global skills", "Every agent's skill list shows these, and the agent loads one when a task matches."),
    ("stack", "Stack skills", "`/setting-up-a-project` links these only into the repos whose files match them, so other projects don't pay for their descriptions."),
    ("user", "User-started skills", "Hidden from the model's skill list. Only the user starts them, by typing `/<name>`."),
]


def describe(description):
    """The description split into (purpose, when to use, when not to use)."""
    purpose, when, not_for = [], [], []
    for sentence in SENTENCE.split(" ".join(description.split())):
        if sentence.startswith("Not "):
            not_for.append(sentence)
        elif sentence.startswith(("Use ", "Only ", "Also ")) or when:
            when.append(sentence)
        else:
            purpose.append(sentence)
    return " ".join(purpose) or "—", " ".join(when) or "—", " ".join(not_for) or "—"


def load(skill_dir):
    fields, body, _ = parse_frontmatter((skill_dir / "SKILL.md").read_text(encoding="utf-8"))
    metadata = fields.get("metadata") if isinstance(fields.get("metadata"), dict) else {}
    if str(fields.get("disable-model-invocation", "")).lower() == "true":
        scope = "user"
    elif str(metadata.get("scope", "")).strip() == "project":
        scope = "stack"
    else:
        scope = "global"
    files = sorted(
        str(path.relative_to(skill_dir))
        for folder in ("references", "assets", "scripts") if (skill_dir / folder).is_dir()
        for path in (skill_dir / folder).rglob("*")
        if path.is_file() and not SKIP & set(path.parts) and not path.name.endswith(("_test.py", ".test.mjs"))
    )
    return {"name": str(fields.get("name") or skill_dir.name), "description": str(fields.get("description", "")),
            "compatibility": str(fields.get("compatibility", "")), "detect": str(metadata.get("detect", "")).split(),
            "scope": scope, "text": str(fields.get("description", "")) + "\n" + body, "files": files}


def works_with(skill, names):
    """The other skills a skill's description or body names, in name order."""
    return [n for n in names if n != skill["name"] and re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", skill["text"])]


def scope_line(skill):
    if skill["scope"] == "user":
        return f"User-started: type `/{skill['name']}`. It's hidden from the model's skill list."
    if skill["scope"] == "stack":
        shown = ", ".join(f"`{d}`" for d in skill["detect"][:4]) or "the files its `detect` list names"
        more = f", and {len(skill['detect']) - 4} more" if len(skill["detect"]) > 4 else ""
        return f"Stack: linked into repos that contain any of {shown}{more}."
    return "Global: in every agent's skill list, and loaded when a task matches."


def entry(skill, names):
    purpose, when, not_for = describe(skill["description"])
    related = works_with(skill, names)
    lines = [f"### Skill: {skill['name']}", "",
             f"- **Scope:** {scope_line(skill)}",
             f"- **Purpose:** {purpose}",
             f"- **When to use:** {when}",
             f"- **When not to use:** {not_for}",
             f"- **How to access:** `skills/{skill['name']}/SKILL.md`" + (f", or type `/{skill['name']}`" if skill["scope"] == "user" else "")]
    if skill["compatibility"]:
        lines.append(f"- **Constraints:** {skill['compatibility']}")
    lines.append("- **Related files:** " + (", ".join(f"`{f}`" for f in skill["files"]) or "none"))
    if related:
        lines.append("- **Works with:** " + ", ".join(f"`{n}`" for n in related))
    return "\n".join(lines)


def build(root):
    skills = [load(d) for d in sorted((Path(root) / "skills").iterdir()) if (d / "SKILL.md").is_file()]
    names = sorted(s["name"] for s in skills)
    out = [HEADER, "## Index", "", "| Skill | Scope | Purpose |", "|---|---|---|"]
    for s in sorted(skills, key=lambda s: s["name"]):
        anchor = "skill-" + s["name"]
        out.append(f"| [`{s['name']}`](#{anchor}) | {s['scope']} | {describe(s['description'])[0]} |")
    for scope, title, intro in SECTIONS:
        group = [s for s in skills if s["scope"] == scope]
        if group:
            out += ["", f"## {title} ({len(group)})", "", intro]
            out += [part for s in sorted(group, key=lambda s: s["name"]) for part in ("", entry(s, names))]
    return "\n".join(out) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build SKILLS.md from the pack's skills.")
    parser.add_argument("root", help="the pack's root folder, which holds skills/")
    parser.add_argument("--check", action="store_true", help="only check that SKILLS.md is current")
    args = parser.parse_args(argv)
    if not (Path(args.root) / "skills").is_dir():
        print(f"{args.root} has no skills/ folder", file=sys.stderr)
        return 2
    target, text = Path(args.root) / "SKILLS.md", build(args.root)
    if args.check:
        if not target.is_file() or target.read_text(encoding="utf-8") != text:
            print(f"SKILLS.md is out of date: run {COMMAND}", file=sys.stderr)
            return 1
        print("SKILLS.md is current")
        return 0
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

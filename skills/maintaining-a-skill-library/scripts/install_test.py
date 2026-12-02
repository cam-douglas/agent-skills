"""Tests for install.py against a throwaway home folder. Run: python3 install_test.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

INSTALL = Path(__file__).with_name("install.py")


def run(home, *args):
    return subprocess.run([sys.executable, "-I", str(INSTALL), *args], env={**os.environ, "HOME": str(home), "AGENTS_SKIP_PACK_HOOKS": "1"},
                          capture_output=True, text=True)


def tree(home):
    return sorted(str(p) for p in home.rglob("*"))


class InstallTest(unittest.TestCase):
    def test_dry_run_apply_repeat_and_uninstall(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / ".claude" / "skills" / "tdd").mkdir(parents=True)  # a skill the pack doesn't own
            (home / ".claude" / "settings.json").write_text(json.dumps({"theme": "dark", "hooks": {}}))
            (home / ".claude" / "CLAUDE.md").write_text("old pointer\n")
            (home / ".agents" / "skills" / "someone-elses-skill").mkdir(parents=True)
            (home / ".codex").mkdir()
            (home / ".codex" / "AGENTS.md").write_text("old\n")
            (home / ".cursor").mkdir()

            before = tree(home)
            dry = run(home)
            self.assertEqual(dry.returncode, 0, dry.stderr)
            self.assertEqual(tree(home), before, "a dry run changes nothing")

            self.assertEqual(run(home, "--apply").returncode, 0)
            self.assertTrue((home / ".agents" / "AGENTS.md").is_symlink())
            self.assertFalse((home / ".agents" / "skills" / "deploying-to-vercel").exists(), "stack skills aren't global")
            self.assertFalse((home / ".claude" / "skills" / "deploying-to-vercel").exists())
            self.assertTrue((home / ".claude" / "skills" / "recording-memory" / "SKILL.md").is_file())
            self.assertTrue((home / ".claude" / "agents" / "security-engineer-subagent.md").is_file())
            self.assertFalse((home / ".claude" / "skills" / "tdd").is_symlink(), "foreign skills stay as they were")
            self.assertTrue((home / ".agents" / "skills" / "someone-elses-skill").is_dir())
            self.assertEqual((home / ".claude" / "CLAUDE.md").read_text(), "@~/.agents/AGENTS.md\n")
            self.assertTrue(list((home / ".claude").glob("CLAUDE.md.bak-*")), "the old CLAUDE.md is backed up")
            settings = json.loads((home / ".claude" / "settings.json").read_text())
            self.assertEqual(settings["theme"], "dark")
            for event in ("PreToolUse", "SessionStart", "Stop"):
                self.assertIn("policy.mjs", json.dumps(settings["hooks"][event]), event)
            self.assertIn("policy.mjs", (home / ".cursor" / "hooks.json").read_text())
            self.assertTrue((home / ".codex" / "AGENTS.md").is_symlink())
            self.assertTrue((home / ".agents" / "memory" / "MEMORY.md").is_file())
            self.assertTrue((home / ".agents" / "memory" / "LESSONS.md").is_file())

            self.assertIn("nothing to change", run(home, "--apply").stdout, "a second install is a no-op")

            self.assertEqual(run(home, "--uninstall", "--apply").returncode, 0)
            self.assertFalse((home / ".agents" / "AGENTS.md").exists())
            self.assertFalse((home / ".claude" / "skills" / "recording-memory").exists())
            self.assertTrue((home / ".claude" / "skills" / "tdd").is_dir())
            hooks = json.loads((home / ".claude" / "settings.json").read_text()).get("hooks", {})
            self.assertNotIn("policy.mjs", json.dumps(hooks))
            self.assertTrue((home / ".agents" / "memory" / "MEMORY.md").is_file(), "memory is the user's data and stays")

    def test_global_skills_list_makes_a_stack_skill_global(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / ".claude").mkdir()
            (home / ".agents").mkdir()
            listed = home / ".agents" / "global-skills.txt"
            listed.write_text("# wanted in every project\nauditing-technical-seo  # search\n")
            self.assertEqual(run(home, "--apply").returncode, 0)
            for client in (".agents", ".claude"):
                self.assertTrue((home / client / "skills" / "auditing-technical-seo" / "SKILL.md").is_file(), client)
            self.assertFalse((home / ".agents" / "skills" / "deploying-to-vercel").exists(), "unlisted stack skills stay out")
            self.assertIn("nothing to change", run(home, "--apply").stdout)
            listed.write_text("")
            self.assertEqual(run(home, "--apply").returncode, 0)
            self.assertFalse((home / ".agents" / "skills" / "auditing-technical-seo").exists(), "unlisted again, so unlinked")
            self.assertFalse((home / ".claude" / "skills" / "auditing-technical-seo").exists())


if __name__ == "__main__":
    unittest.main()

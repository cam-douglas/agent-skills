"""Tests for bootstrap.sh in a throwaway repo. Run: python3 bootstrap_test.py"""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

BOOTSTRAP = Path(__file__).with_name("bootstrap.sh")
ENV = {**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1"}


def run(repo, *args):
    return subprocess.run(["sh", str(BOOTSTRAP), *args], cwd=repo, env=ENV, capture_output=True, text=True)


class BootstrapTest(unittest.TestCase):
    def test_dry_run_apply_and_repeat(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q", str(repo)], env=ENV, check=True)
            (repo / "AGENTS.md").write_text("# Mine\n")  # an existing file must survive

            dry = run(repo)
            self.assertEqual(dry.returncode, 0, dry.stderr)
            self.assertIn("would add", dry.stdout)
            self.assertFalse((repo / ".agents").exists(), "a dry run creates nothing")

            applied = run(repo, "--apply", "--cursor")
            self.assertEqual(applied.returncode, 0, applied.stderr)
            self.assertEqual((repo / "AGENTS.md").read_text(), "# Mine\n")
            self.assertEqual((repo / "CLAUDE.md").read_text(), "@AGENTS.md\n")
            for path in ["docs/README.md", ".cursor/STATE.md", ".cursor/MEMORY.md",
                         ".cursor/BLOCKERS.md", ".cursor/DECISIONS.md", ".cursor/LESSONS.md",
                         ".cursor/PROJECT.md", ".cursor/memories", ".cursor/task",
                         ".cursor/handover", ".cursorignore", ".git/hooks/pre-commit"]:
                self.assertTrue((repo / path).exists(), path)
            self.assertIn("!.env.example", (repo / ".gitignore").read_text())

            again = run(repo, "--apply")
            self.assertEqual(again.returncode, 0, again.stderr)
            self.assertNotIn("created", again.stdout, "a second run adds nothing")

    def test_stack_skills_are_linked_only_where_detected(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as home:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q", str(repo)], env=ENV, check=True)
            (repo / "package.json").write_text('{"dependencies": {"@supabase/supabase-js": "^2"}}\n')
            env = {**ENV, "HOME": home}
            dry = subprocess.run(["sh", str(BOOTSTRAP)], cwd=repo, env=env, capture_output=True, text=True)
            self.assertIn("migrating-supabase-schema", dry.stdout)
            applied = subprocess.run(["sh", str(BOOTSTRAP), "--apply"], cwd=repo, env=env, capture_output=True, text=True)
            self.assertEqual(applied.returncode, 0, applied.stderr)
            link = repo / ".agents" / "skills" / "migrating-supabase-schema"
            self.assertTrue(link.is_symlink() and (link / "SKILL.md").is_file())
            self.assertTrue((repo / ".claude" / "skills" / "migrating-supabase-schema" / "SKILL.md").is_file())
            self.assertFalse((repo / ".agents" / "skills" / "deploying-to-vercel").exists(), "no Vercel files here")
            excluded = (repo / ".git" / "info" / "exclude").read_text().split("\n")
            self.assertIn(".agents/skills/migrating-supabase-schema", excluded, "machine-specific links stay out of commits")
            self.assertIn(".claude/skills", excluded)

    def test_a_stack_skill_already_global_is_not_linked_again(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as home:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q", str(repo)], env=ENV, check=True)
            (repo / "package.json").write_text('{"dependencies": {"@supabase/supabase-js": "^2"}}\n')
            (Path(home) / ".agents" / "skills" / "migrating-supabase-schema").mkdir(parents=True)
            result = subprocess.run(["sh", str(BOOTSTRAP), "--apply"], cwd=repo, env={**ENV, "HOME": home},
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((repo / ".agents" / "skills" / "migrating-supabase-schema").exists())
            self.assertFalse((repo / ".claude" / "skills").exists())


if __name__ == "__main__":
    unittest.main()

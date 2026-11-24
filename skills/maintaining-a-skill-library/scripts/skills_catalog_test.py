"""Tests for skills_catalog.py. Run: python3 skills_catalog_test.py"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from skills_catalog import build, describe, main  # noqa: E402


def skill(root, name, frontmatter, body="", files=()):
    folder = Path(root, "skills", name)
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(f"---\nname: {name}\n{frontmatter}---\n\n# {name}\n\n{body}\n", encoding="utf-8")
    for file in files:
        (folder / file).parent.mkdir(parents=True, exist_ok=True)
        (folder / file).write_text("x", encoding="utf-8")


class CatalogTest(unittest.TestCase):
    def test_the_description_splits_into_its_three_parts(self):
        self.assertEqual(describe("Does a thing for you. Use when X happens. Not for Y (other-skill)."),
                         ("Does a thing for you.", "Use when X happens.", "Not for Y (other-skill)."))
        self.assertEqual(describe("Runs a flow. Only when the user asks."), ("Runs a flow.", "Only when the user asks.", "—"))

    def test_entries_are_grouped_by_scope_with_files_and_siblings(self):
        with tempfile.TemporaryDirectory() as root:
            skill(root, "alpha-tool", "description: Does alpha. Use for alpha work. Not for beta (beta-tool).\n",
                  "Then hand over to `beta-tool`.", ["references/guide.md", "scripts/run.py", "scripts/run_test.py"])
            skill(root, "beta-tool", "description: Does beta. Use for beta work. Not for alpha.\n"
                  "metadata:\n  scope: project\n  detect: a.json b.json c.json d.json e.json\n")
            skill(root, "gamma-flow", "description: Runs gamma. Only when the user asks.\ndisable-model-invocation: true\n")
            text = build(root)
        for expected in ("## Global skills (1)", "## Stack skills (1)", "## User-started skills (1)",
                         "| [`alpha-tool`](#skill-alpha-tool) | global | Does alpha. |",
                         "- **When not to use:** Not for beta (beta-tool).",
                         "- **Related files:** `references/guide.md`, `scripts/run.py`",
                         "- **Works with:** `beta-tool`",
                         "contain any of `a.json`, `b.json`, `c.json`, `d.json`, and 1 more.",
                         "or type `/gamma-flow`"):
            self.assertIn(expected, text)
        self.assertNotIn("run_test.py", text)

    def test_check_fails_until_the_catalog_is_regenerated(self):
        with tempfile.TemporaryDirectory() as root:
            skill(root, "alpha-tool", "description: Does alpha. Use for alpha work. Not for beta.\n")
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main([root, "--check"]), 1)  # no SKILLS.md yet
                self.assertEqual(main([root]), 0)
                self.assertEqual(main([root, "--check"]), 0)
                skill(root, "beta-tool", "description: Does beta. Use for beta work. Not for alpha.\n")
                self.assertEqual(main([root, "--check"]), 1)  # a new skill makes it stale
                self.assertEqual(main([str(Path(root, "missing"))]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)

"""Tests for check_skills.py. Run from anywhere: python3 check_skills_test.py"""
import importlib.util
import sys
import json
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("check_skills", Path(__file__).with_name("check_skills.py"))
cs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cs)

GOOD = ("Formats SQL migration files to the team layout and checks their file names. Use when writing or "
        "reviewing files in migrations/, or when the user mentions migration formatting. Not for running "
        "migrations, which is applying-migrations.")


def make_skill(root, name, desc=GOOD, body="# Title\n\nDo the thing.\n", evals=True):
    folder = root / "skills" / name
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {desc}\n---\n{body}")
    if evals:
        cases = [{"skills": [name], "query": f"q{n}", "should_trigger": n < 3, "expected_behavior": ["x"]}
                 for n in range(4)]
        (folder / "evals").mkdir()
        (folder / "evals" / "evals.json").write_text(json.dumps(cases))
    return folder


class CheckSkillsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_good_skill_is_clean(self):
        result = cs.check_skill(make_skill(self.root, "formatting-migrations"))
        self.assertEqual((result["errors"], result["warnings"]), ([], []))

    def test_list_values_parse(self):
        skill = make_skill(self.root, "scoped-skill")
        md = skill / "SKILL.md"
        md.write_text(md.read_text().replace("\n---\n", '\npaths:\n  - "**/docs/**"\n  - src/*.py\n---\n', 1))
        self.assertEqual(cs.check_skill(skill)["errors"], [])
        self.assertEqual(cs.parse_frontmatter(md.read_text())[0]["paths"], ["**/docs/**", "src/*.py"])

    def test_spec_errors(self):
        self.assertTrue(any("name" in e for e in cs.check_skill(make_skill(self.root, "Bad--Name"))["errors"]))
        colon = make_skill(self.root, "colon-skill", desc=GOOD.replace("which is", "use:") + " Use: this")
        self.assertTrue(any("quote it" in e for e in cs.check_skill(colon)["errors"]))
        linked = make_skill(self.root, "linking-skill", body="Read [ref](references/missing.md).\n")
        self.assertTrue(any("broken link" in e for e in cs.check_skill(linked)["errors"]))
        nested = make_skill(self.root, "nested-skill")
        (nested / "assets").mkdir()
        (nested / "assets" / "SKILL.md").write_text("example")
        self.assertTrue(any("nested SKILL.md" in e for e in cs.check_skill(nested)["errors"]))

    def test_convention_warnings(self):
        vague = cs.check_skill(make_skill(self.root, "vague-skill", desc="Helps with PDFs."))
        self.assertTrue(any("Not for" in w for w in vague["warnings"]))
        self.assertTrue(any("aim for 200-400" in w for w in vague["warnings"]))
        self.assertIn("no evals/evals.json", cs.check_skill(make_skill(self.root, "bare-skill", evals=False))["warnings"])
        orphan = make_skill(self.root, "orphan-skill")
        (orphan / "references").mkdir()
        (orphan / "references" / "unused.md").write_text("# Unused\n")
        self.assertTrue(any("never mentioned" in w for w in cs.check_skill(orphan)["warnings"]))

    def test_library_index_and_overlap(self):
        make_skill(self.root, "formatting-migrations")
        make_skill(self.root, "formatting-migration-files")  # same description, so they overlap
        (self.root / "AGENTS.md").write_text("Load `formatting-migrations` or `missing-skill`.\n")
        _, errors, warnings, _ = cs.check_library(self.root)
        self.assertTrue(any("missing-skill" in e for e in errors))
        self.assertTrue(any("formatting-migration-files" in e for e in errors))
        self.assertTrue(any("overlap" in w for w in warnings))

    def test_project_scope(self):
        def scoped(name, meta):
            folder = make_skill(self.root, name)
            md = folder / "SKILL.md"
            md.write_text(md.read_text().replace("\n---\n# Title", f"\nmetadata:\n{meta}---\n# Title", 1))
            return cs.check_skill(folder)
        good = scoped("deploying-widgets", "  scope: project\n  detect: widgets.json package.json:@widgets/\n")
        self.assertEqual((good["scope"], good["errors"], good["warnings"]), ("project", [], []))
        self.assertTrue(any("no detect" in w for w in scoped("deploying-gadgets", "  scope: project\n")["warnings"]))
        self.assertTrue(any("must be global or project" in e for e in scoped("deploying-gizmos", "  scope: team\n")["errors"]))
        (self.root / "AGENTS.md").write_text("No skills listed here.\n")
        _, errors, _, _ = cs.check_library(self.root)
        self.assertFalse(any("deploying-widgets" in e for e in errors), "the global index needn't list project skills")


if __name__ == "__main__":
    unittest.main()

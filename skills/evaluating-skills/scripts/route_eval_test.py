"""Tests for route_eval.py. Run from anywhere: python3 route_eval_test.py"""
import contextlib
import importlib.util
import sys
import io
import json
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("route_eval", Path(__file__).with_name("route_eval.py"))
re_ = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(re_)


def skill(root, name, description, cases, explicit=False):
    folder = root / "skills" / name
    (folder / "evals").mkdir(parents=True)
    extra = "disable-model-invocation: true\n" if explicit else ""
    (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {description}\n{extra}---\n# x\n")
    (folder / "evals" / "evals.json").write_text(json.dumps(cases))


class RouteEvalTest(unittest.TestCase):
    def test_prompt_and_score(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill(root, "deploying-apps", "Deploys apps to production servers.", [
                {"skills": ["deploying-apps"], "query": "deploy the app", "should_trigger": True, "expected_behavior": ["x"]},
                {"skills": ["deploying-apps"], "query": "write the readme", "should_trigger": False,
                 "expected_behavior": ["Uses writing-docs instead"]}])
            skill(root, "writing-docs", "Writes documentation and readme files.", [])
            skill(root, "secret-workflow", "Explicit only.", [], explicit=True)
            library, listed, cases = re_.load(["", "", str(root)])
            self.assertEqual({s["name"] for s in listed}, {"deploying-apps", "writing-docs"}, "explicit-only skills are hidden")
            self.assertIn("## Requests", re_.prompt(listed, cases))
            right = {str(n): (c["skill"] if c["trigger"] else "writing-docs") for n, c in enumerate(cases, 1)}
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(re_.score(cases, right), 0)
                self.assertEqual(re_.score(cases, {str(n): "deploying-apps" for n in range(1, 3)}), 1)
                self.assertEqual(re_.score(cases, re_.lexical(listed, cases)), 0)


if __name__ == "__main__":
    unittest.main()

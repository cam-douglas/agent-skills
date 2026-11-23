#!/usr/bin/env python3
"""Routing eval across a whole skill library.

  python3 route_eval.py prompt  <library-root> [--extra DIR ...]   print a routing prompt for a fresh session
  python3 route_eval.py score   <library-root> <reply.json>        score that session's JSON reply
  python3 route_eval.py lexical <library-root> [--extra DIR ...]   word-overlap stand-in, no model needed

The skill list is every model-invocable skill, as a client would show it. The cases are those skills'
eval queries. --extra adds other skill folders (such as ~/.claude/skills) as realistic distractors.
"""
import json
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

WORD = re.compile(r"[a-z][a-z0-9]+")
INSTEAD = re.compile(r"[Uu]ses ([a-z0-9]+(?:-[a-z0-9]+)+)")


def frontmatter(path):
    """name, description and disable-model-invocation from a SKILL.md, including folded descriptions."""
    lines = path.read_text(encoding="utf-8").split("\n")
    if not lines or lines[0].strip() != "---":
        return {}
    fields, key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line[:1] in (" ", "\t") and key:
            fields[key] = (fields[key] + " " + line.strip()).strip()
            continue
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        fields[key] = "" if value in (">", ">-", "|", "|-") else value.strip("\"'")
    return fields


def skills_in(folder):
    found = []
    for skill_md in sorted(Path(folder).expanduser().glob("*/SKILL.md")):
        fields = frontmatter(skill_md)
        if fields.get("name") and str(fields.get("disable-model-invocation", "")).lower() != "true":
            found.append({"name": fields["name"], "description": fields.get("description", ""), "dir": skill_md.parent})
    return found


def cases_for(library):
    cases = []
    for skill in library:
        evals = skill["dir"] / "evals" / "evals.json"
        if not evals.is_file():
            continue
        for case in json.loads(evals.read_text(encoding="utf-8")):
            alternative = next((m.group(1) for e in case["expected_behavior"] for m in [INSTEAD.search(e)] if m), None)
            cases.append({"skill": skill["name"], "query": case["query"], "files": case.get("files", []),
                          "trigger": case["should_trigger"], "alternative": alternative})
    random.Random(7).shuffle(cases)  # mix the skills, deterministically
    return cases


def load(argv):
    root = Path(argv[2])
    extras = [argv[i + 1] for i, a in enumerate(argv) if a == "--extra" and i + 1 < len(argv)]
    library = skills_in(root / "skills")
    names = {s["name"] for s in library}
    listed = library + [s for folder in extras for s in skills_in(folder) if s["name"] not in names]
    return library, listed, cases_for(library)


def prompt(listed, cases):
    out = ["You are routing requests for a coding agent. Below is the agent's skill list. For each numbered request,",
           "choose the one skill the agent should load first, or \"none\" if no skill fits. Reply with JSON only,",
           'mapping each number to a skill name or "none", for example {"1": "skill-name", "2": "none"}.', "", "## Skills"]
    out += [f"- {s['name']}: {s['description']}" for s in sorted(listed, key=lambda s: s["name"])]
    out += ["", "## Requests"]
    for n, case in enumerate(cases, 1):
        files = f" (files present: {', '.join(case['files'])})" if case["files"] else ""
        out.append(f"{n}. {case['query']}{files}")
    return "\n".join(out)


def score(cases, answers):
    per_skill, misses = {}, []
    for n, case in enumerate(cases, 1):
        got = str(answers.get(str(n), "none")).strip()
        ok = got == case["skill"] if case["trigger"] else got != case["skill"]
        stats = per_skill.setdefault(case["skill"], {"hit": 0, "trig": 0, "quiet": 0, "near": 0})
        stats["trig" if case["trigger"] else "near"] += 1
        stats["hit" if case["trigger"] else "quiet"] += ok
        if not ok:
            want = case["skill"] if case["trigger"] else f"anything but {case['skill']}"
            misses.append(f"#{n} {case['query'][:70]!r}: got {got}, wanted {want}")
    total = sum(s["hit"] + s["quiet"] for s in per_skill.values())
    print(f"routing accuracy: {total}/{len(cases)}")
    for name, s in sorted(per_skill.items()):
        print(f"  {name:32} triggers {s['hit']}/{s['trig']}  near misses quiet {s['quiet']}/{s['near']}")
    print("\n".join(misses) or "no misroutes")
    return 0 if not misses else 1


def lexical(listed, cases):
    docs = {s["name"]: Counter(WORD.findall((s["name"].replace("-", " ") + " " + s["description"]).lower())) for s in listed}
    df = Counter(w for words in docs.values() for w in words)
    idf = {w: math.log(len(docs) / df[w]) + 1 for w in df}

    def vector(words):
        return {w: c * idf.get(w, 0) for w, c in words.items()}

    vectors = {name: vector(words) for name, words in docs.items()}
    answers = {}
    for n, case in enumerate(cases, 1):
        q = vector(Counter(WORD.findall(case["query"].lower())))
        def cosine(v):
            dot = sum(q[w] * v.get(w, 0) for w in q)
            return dot / (math.sqrt(sum(x * x for x in q.values())) * math.sqrt(sum(x * x for x in v.values())) or 1)
        answers[str(n)] = max(vectors, key=lambda name: cosine(vectors[name]))
    return answers


def main(argv):
    if len(argv) < 3 or argv[1] not in ("prompt", "score", "lexical"):
        print(__doc__.strip())
        return 2
    library, listed, cases = load(argv)
    if argv[1] == "prompt":
        print(prompt(listed, cases))
        return 0
    if argv[1] == "lexical":
        return score(cases, lexical(listed, cases))
    reply = Path(argv[3]).read_text(encoding="utf-8")
    reply = re.sub(r"^```(?:json)?|```$", "", reply.strip(), flags=re.M)
    return score(cases, json.loads(reply))


if __name__ == "__main__":
    sys.exit(main(sys.argv))

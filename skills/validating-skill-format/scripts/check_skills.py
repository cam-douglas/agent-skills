#!/usr/bin/env python3
"""Check skills against the Agent Skills spec (agentskills.io) and this library's conventions.

Usage:
  python3 check_skills.py skill <skill-dir> [<skill-dir> ...]
  python3 check_skills.py library <library-root> [--index AGENTS.md]

Errors break the spec or will break loading. Warnings break a convention.
Exits 1 if there is any error, 2 on bad usage.
"""
import json
import re
import sys
from itertools import combinations
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Documented client extensions (see references/clients.md); accepted without a warning.
CLIENT_KEYS = {"disable-model-invocation", "user-invocable", "paths", "context", "when_to_use",
               "argument-hint", "model", "agent", "hooks"}
STRING_KEYS = {"name", "description", "license", "compatibility", "allowed-tools", "when_to_use"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
INDEX_RE = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`")
FENCE_RE = re.compile(r"^```.*?^```", re.S | re.M)
CODE_RE = re.compile(r"`[^`\n]*`")  # inline code: examples, not links
WORD_RE = re.compile(r"[a-z][a-z0-9]{2,}")
STOPWORDS = set("""and the for with when use not which that this from into any are its their your than
then them they what where will can does each other such only also more most some skill skills""".split())
SIMILAR = 0.4  # word overlap (Jaccard) at which two descriptions may shadow each other


def est_tokens(text):
    return int(len(text.split()) * 1.33)


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_frontmatter(text):
    """Parse the YAML subset skills use. Returns (fields, body, problems)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text, ["SKILL.md must start with a --- frontmatter line"]
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return {}, text, ["frontmatter is never closed with ---"]
    fields, problems, i = {}, [], 1
    while i < end:
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in " \t":
            problems.append(f"frontmatter line {i}: unexpected indentation")
            continue
        key, sep, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if not sep or not key:
            problems.append(f"frontmatter line {i}: expected 'key: value'")
            continue
        if key in fields:
            problems.append(f"frontmatter key '{key}' appears twice")
        block = []
        while i < end and (not lines[i].strip() or lines[i][0] in " \t"):
            if lines[i].strip():
                block.append(lines[i].strip())
            i += 1
        if value == "" and block and all(b.startswith("- ") for b in block):  # a list, e.g. paths
            fields[key] = [unquote(b[2:].strip()) for b in block]
        elif value == "":  # nested map, e.g. metadata
            pairs = [b.partition(":") for b in block]
            if any(not sep for _, sep, _ in pairs):
                problems.append(f"'{key}': indented lines must be 'key: value'")
            fields[key] = {k.strip(): unquote(v.strip()) for k, sep, v in pairs if sep}
        elif value[0] in ">|":  # block scalar
            fields[key] = (" " if value[0] == ">" else "\n").join(block)
        else:
            if block:
                problems.append(f"'{key}': value continues on indented lines; quote it or use >-")
            if value[0] in "\"'":
                if len(value) < 2 or value[-1] != value[0]:
                    problems.append(f"'{key}': unterminated quote")
                value = unquote(value)
            elif key in STRING_KEYS:
                if ": " in value or " #" in value:
                    problems.append(f"'{key}': plain value contains ': ' or ' #'; quote it or reword it")
                if value[0] in "[]{}*&!%@`,?":
                    problems.append(f"'{key}': value starts with a YAML indicator; quote it")
            fields[key] = value
    return fields, "\n".join(lines[end + 1:]), problems


def words(text):
    return {w for w in WORD_RE.findall(text.lower()) if w not in STOPWORDS}


def similarity(a, b):
    wa, wb = words(a), words(b)
    return len(wa & wb) / len(wa | wb) if wa and wb else 0.0


def check_evals(skill, errors, warnings):
    path = skill / "evals" / "evals.json"
    if not path.is_file():
        warnings.append("no evals/evals.json")
        return
    try:
        cases = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        errors.append(f"evals/evals.json is not valid JSON ({exc})")
        return
    if not isinstance(cases, list):
        errors.append("evals/evals.json must be a JSON array of cases")
        return
    keys = {"skills", "query", "should_trigger", "expected_behavior"}
    bad = [n for n, case in enumerate(cases) if not isinstance(case, dict) or not keys <= case.keys()]
    if bad:
        errors.append(f"evals cases {bad} lack one of {sorted(keys)}")
    hits = sum(1 for c in cases if isinstance(c, dict) and c.get("should_trigger") is True)
    misses = sum(1 for c in cases if isinstance(c, dict) and c.get("should_trigger") is False)
    if hits < 3 or misses < 1:
        warnings.append(f"evals have {hits} should-trigger and {misses} near-miss cases; need at least 3 and 1")


TEST_FILE = re.compile(r"(?:_test\.py|\.test\.mjs)$")


def check_reachable(skill, skill_md, warnings):
    """Warn about bundled files SKILL.md never mentions: agents can't find them, so they're never used."""
    text = skill_md.read_text(encoding="utf-8")
    for folder in ("references", "assets", "scripts"):
        for path in sorted((skill / folder).rglob("*")) if (skill / folder).is_dir() else []:
            if not path.is_file() or path.name.startswith(".") or "__pycache__" in path.parts or TEST_FILE.search(path.name):
                continue
            rel = path.relative_to(skill).as_posix()
            if rel not in text and path.name not in text and path.stem not in text:
                warnings.append(f"{rel} is never mentioned in SKILL.md, so agents won't find it")


def check_files(skill, skill_md, errors, warnings):
    check_reachable(skill, skill_md, warnings)
    for path in sorted(skill.rglob("*")):
        rel = path.relative_to(skill)
        if path.name == "SKILL.md" and path != skill_md:
            errors.append(f"{rel}: a nested SKILL.md confuses discovery; rename it")
        if path.suffix != ".md" or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for target in LINK_RE.findall(CODE_RE.sub("", FENCE_RE.sub("", text))):
            if re.match(r"[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                continue  # URLs, mailto: and in-page anchors
            target = target.split("#")[0]
            if not (path.parent / target).exists():
                errors.append(f"{rel}: broken link {target}")
            elif path != skill_md and rel.parts[0] == "references" and target.endswith(".md"):
                warnings.append(f"{rel}: links to {target}; references should stay one hop from SKILL.md")
        head = "\n".join(text.split("\n")[:40])
        if text.count("\n") > 100 and not re.search(r"^#+ .*contents", head, re.I | re.M):
            warnings.append(f"{rel}: over 100 lines with no table of contents near the top")


def check_skill(skill):
    """Check one skill folder. Returns a dict with name, description, auto, sizes, errors, warnings."""
    skill = Path(skill)
    skill_md = skill / "SKILL.md"
    result = {"name": skill.name, "description": "", "auto": True, "scope": "global", "lines": 0, "tokens": 0,
              "errors": [], "warnings": []}
    if not skill_md.is_file():
        result["errors"].append("no SKILL.md")
        return result
    errors, warnings = result["errors"], result["warnings"]
    fields, body, problems = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    errors += problems
    for key in fields:
        if key not in SPEC_KEYS | CLIENT_KEYS:
            warnings.append(f"frontmatter key '{key}' is neither in the spec nor a known client extension")
    for key in STRING_KEYS & fields.keys():
        if not isinstance(fields[key], str):
            errors.append(f"'{key}' must be a single string")
    name = fields.get("name") if isinstance(fields.get("name"), str) else ""
    desc = fields.get("description") if isinstance(fields.get("description"), str) else ""
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"name '{name}' must be 1-64 lowercase letters, digits and single hyphens")
    elif name != skill.name:
        errors.append(f"name '{name}' must equal the folder name '{skill.name}'")
    if re.search(r"anthropic|claude", name):
        warnings.append("name contains 'anthropic' or 'claude', which the Anthropic platform rejects")
    if not 1 <= len(desc) <= 1024:
        errors.append(f"description must be 1-1024 characters (it has {len(desc)})")
    else:
        if re.search(r"[<>]", desc):
            errors.append("description contains < or >; XML tags are not allowed")
        if not 100 <= len(desc) <= 400:
            warnings.append(f"description is {len(desc)} characters; aim for 200-400")
        if re.match(r"(I|You|We|My|Our)\b", desc):
            warnings.append("description should be written in the third person")
    compat = fields.get("compatibility")
    if compat is not None and not (isinstance(compat, str) and 1 <= len(compat) <= 500):
        errors.append("compatibility must be 1-500 characters")
    meta = fields.get("metadata")
    if meta is not None and not (isinstance(meta, dict) and all(isinstance(v, str) for v in meta.values())):
        errors.append("metadata must be a map of string keys to string values")
    scope = meta.get("scope", "global") if isinstance(meta, dict) else "global"
    if scope not in ("global", "project"):
        errors.append(f"metadata scope '{scope}' must be global or project")
    elif scope == "project" and not meta.get("detect"):
        warnings.append("project-scoped, but metadata has no detect paths, so setting-up-a-project can't link it")
    explicit = str(fields.get("disable-model-invocation", "")).lower() == "true"
    result.update(name=name or skill.name, description=desc, auto=not explicit, scope=scope)
    if explicit:
        codex = skill / "agents" / "openai.yaml"
        if not codex.is_file() or "allow_implicit_invocation: false" not in codex.read_text(encoding="utf-8"):
            warnings.append("explicit-only, but no agents/openai.yaml with allow_implicit_invocation: false for Codex")
    elif desc and "Not for" not in desc:
        warnings.append("description has no 'Not for' sentence naming the nearest look-alike")
    result["lines"], result["tokens"] = body.count("\n"), est_tokens(body)
    if result["lines"] >= 500 or result["tokens"] >= 5000:
        errors.append(f"body is {result['lines']} lines, ~{result['tokens']} tokens; the spec limit is 500 lines, 5,000 tokens")
    elif result["lines"] > 200 or result["tokens"] > 2000:
        warnings.append(f"body is {result['lines']} lines, ~{result['tokens']} tokens; aim for 50-200 lines, under 2,000")
    check_files(skill, skill_md, errors, warnings)
    check_evals(skill, errors, warnings)
    return result


def check_library(root, index_name="AGENTS.md"):
    """Check every skill under root/skills plus the index. Returns (results, errors, warnings, notes)."""
    root = Path(root)
    results = [check_skill(p) for p in sorted((root / "skills").iterdir())
               if p.is_dir() and not p.name.startswith(".")]
    errors, warnings, notes = [], [], []
    auto = [r for r in results if r["auto"]]
    every = auto  # project-scoped skills can meet any global one inside a repo, so all pairs are compared
    auto = [r for r in auto if r["scope"] != "project"]  # the global index and budget cover global skills only
    index = root / index_name
    if not index.is_file():
        warnings.append(f"no {index_name} index")
    else:
        text = index.read_text(encoding="utf-8")
        lines = text.count("\n")
        notes.append(f"{index_name}: {lines} lines, ~{est_tokens(text)} tokens")
        if lines >= 200:
            errors.append(f"{index_name} is {lines} lines; always-on files must stay under 200, aim for 60")
        elif lines > 60:
            warnings.append(f"{index_name} is {lines} lines; aim for 60 or fewer")
        listed = set(INDEX_RE.findall(text))
        for ref in sorted(listed - {r["name"] for r in results}):
            errors.append(f"{index_name} names a skill that doesn't exist: {ref}")
        for r in auto:
            if r["name"] not in listed:
                errors.append(f"{index_name} doesn't list the model-invocable skill {r['name']}")
    if len(auto) > 20:
        warnings.append(f"{len(auto)} model-invocable skills; past about 20, group the index by domain "
                        "and make user-started workflows explicit-only")
    for a, b in combinations(every, 2):
        overlap = similarity(a["description"], b["description"])
        if overlap >= SIMILAR:
            warnings.append(f"descriptions of {a['name']} and {b['name']} overlap ({overlap:.2f}); "
                            "sharpen their 'Not for' sentences or merge them")
    total = sum(len(r["description"]) for r in auto)
    notes.append(f"library: {len(auto)} global model-invocable, {len(every) - len(auto)} project-scoped and "
                 f"{len(results) - len(every)} explicit-only skills; {total} global description characters "
                 f"(~{total // 4} tokens per request)")
    return results, errors, warnings, notes


def report(results, errors=(), warnings=(), notes=()):
    """Print one line per skill plus its problems. Returns the error count."""
    count_errors = len(errors) + sum(len(r["errors"]) for r in results)
    count_warnings = len(warnings) + sum(len(r["warnings"]) for r in results)
    for r in results:
        flag = "  [explicit-only]" if not r["auto"] else "  [project]" if r["scope"] == "project" else ""
        print(f"{r['name']:32} desc={len(r['description']):4} chars  body={r['lines']:3} lines "
              f"~{r['tokens']:5} tokens{flag}")
        for message in r["errors"]:
            print(f"  error: {message}")
        for message in r["warnings"]:
            print(f"  warning: {message}")
    for message in notes:
        print(message)
    for message in errors:
        print(f"error: {message}")
    for message in warnings:
        print(f"warning: {message}")
    print(f"RESULT: {count_errors} errors, {count_warnings} warnings")
    return count_errors


def main(argv):
    if len(argv) < 3 or argv[1] not in ("skill", "library"):
        print(__doc__.strip())
        return 2
    if argv[1] == "skill":
        return 1 if report([check_skill(p) for p in argv[2:]]) else 0
    root = Path(argv[2])
    index_name = argv[argv.index("--index") + 1] if "--index" in argv[:-1] else "AGENTS.md"
    if not (root / "skills").is_dir():
        print(f"error: {root / 'skills'} not found")
        return 2
    return 1 if report(*check_library(root, index_name)) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

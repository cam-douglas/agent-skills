---
name: validating-skill-format
description: Checks a skill folder against the Agent Skills spec and each client's extensions (name and description rules, optional fields, layout, links, size limits, discovery paths). Use when validating a SKILL.md, fixing a validator error, porting a skill to another agent, or when a client doesn't list a skill. Not for judging content quality, which is writing-skill-instructions.
compatibility: The checker needs Python 3.8 or later. skills-ref is optional.
---

# Validating skill format

Run the checker and fix what it reports. Then check the client-specific rules for every client the skill must work in.

## Procedure

1. Run the checker, from this skill's folder:
   - for one skill: `python3 scripts/check_skills.py skill <path-to-skill>`
   - for a whole library: `python3 scripts/check_skills.py library <library-root> [--index AGENTS.md]`. This also checks the AGENTS.md index, the skill budget and descriptions that look alike.
   - for a whole pack, including the tests of every bundled script: `sh scripts/check-all.sh`
2. Fix every error. Warnings flag broken conventions: fix them too, unless you've recorded a reason not to.
3. If `skills-ref` is installed, also run `skills-ref validate <path-to-skill>`. This is the reference validator from github.com/agentskills/agentskills.
4. For each client the skill targets, check [references/clients.md](references/clients.md) for its discovery path, extra frontmatter, explicit-only switch and limits.
5. Open each client and confirm the skill appears in its skill list, for example with `/skills`. An explicit-only skill should be callable by the user but missing from the model's list.

## Spec rules (agentskills.io)

SKILL.md starts with YAML frontmatter between two `---` lines, followed by a markdown body that has no format restrictions.

| Field | Required | Rule |
|---|---|---|
| `name` | Yes | 1–64 characters: lowercase `a–z`, `0–9` and hyphens. It can't start or end with a hyphen, can't contain `--`, and must equal the parent folder's name |
| `description` | Yes | 1–1,024 characters, not empty. Says what the skill does and when to use it, with the keywords tasks will contain |
| `license` | No | Keep it short: a license name, or the name of a bundled file. Example: `Proprietary. LICENSE.txt has complete terms` |
| `compatibility` | No | 1–500 characters. Include it only when the skill has environment requirements, such as the target product, system packages or network access. Examples: `Requires git, docker, jq, and access to the internet`, `Requires Python 3.14+ and uv`. Most skills don't need it |
| `metadata` | No | A map of string keys to string values, for properties the spec doesn't define. Use distinctive key names. Example: `author: example-org`, `version: "1.0"`. This pack's checker also reads `scope` (`global` or `project`) and `detect`, for stack skills (`maintaining-a-skill-library`) |
| `allowed-tools` | No | A space-separated list of pre-approved tools, such as `Bash(git:*) Bash(jq:*) Read`. Experimental, so client support varies |

Valid names: `pdf-processing`, `data-analysis`, `code-review`.

Invalid names:
- `PDF-Processing` (uppercase)
- `-pdf` (starts with a hyphen)
- `pdf--processing` (consecutive hyphens)

**Layout.** `SKILL.md` is required. These folders are optional, and any other files are allowed:
- `scripts/`, code the agent runs
- `references/`, docs read on demand
- `assets/`, templates, images and data

Link to files with relative paths from the skill root, and keep references one level deep.

**Sizes.** Metadata is about 100 tokens. Keep the body under 5,000 tokens and SKILL.md under 500 lines.

## Never

- **Add client-specific keys to a skill that must pass strict validation** without recording the tradeoff (see references/clients.md).
- **Write a YAML value that breaks parsing.** A plain value containing `: ` or ` #` fails, so quote it or reword it.
- **Name an example file `SKILL.md` inside another skill.** It can confuse discovery and validators.

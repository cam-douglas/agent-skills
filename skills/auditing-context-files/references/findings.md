# Audit findings checklist

Read this during step 3 of the audit, to find problems, and during step 4, to map legacy files.

## Contents
- Problems to look for
- Legacy formats and their new homes

## Problems to look for

| Problem | How to spot it | Usual fix |
|---|---|---|
| Always-on bloat | More than about 1.5k tokens always on, or any always-on file over 60 lines | Move procedures into skills, and delete discoverable lines |
| Discoverable content | Overviews, directory trees, restated README content, tech-stack descriptions | Delete it |
| Loaded twice | The same file or pointer loads from two directories, or a large file is pulled in by `@import` | Keep one copy |
| Duplicated facts | The same rule or value appears in several files (search for it) | Give it one home, and make the other files point to it by name |
| Drift | Copies of one fact disagree | Ask the user which value is right, then give it one home |
| Router files | Files that list skills or instructions and say when to read each | Delete them. The client's skill list and the AGENTS.md index already do this |
| Long reach | More than 2 reads from the skill list to reach a procedure | Flatten it into SKILL.md plus at most one reference |
| Prose rules that must hold | "Never" or "always" rules about git, secrets or production | Move them into a hook, permission rule or CI check (`enforcing-rules-in-code`), leaving one line of prose |
| Routing risk | More than about 20 model-invocable skills, descriptions that look alike, no "Not for" sentence, or user-started workflows the model can invoke | Rewrite the descriptions (`writing-skill-descriptions`), make workflows explicit-only, or merge skills |
| Oversized skills | A body over 500 lines or 5k tokens, or over 200 lines with case-specific sections | Split it (`linking-context-files`) |
| Nested references | A reference that points to another reference | Flatten them |
| Client-only mechanisms | Rules that only one client routes, such as agent-requested `.mdc` files | Convert them into skills |
| Instructions mixed with state | STATE.md, logs or memory inside the instruction tree, or loaded at startup | Move them to tier 3, in each project |
| Copies in each project | The whole instruction tree copied into every repo | Keep one global library, with only project facts in each repo |
| Missing evals | Skills without `evals/evals.json` | Write evals (`evaluating-skills`) |
| Unvetted third-party skills | Unpinned, or with scripts nobody has read | Vet them (`vetting-third-party-skills`) |
| Generated text nobody reviewed | Context written by an LLM that no one checked | Review it, or delete it |
| Changing always-on content | Dates, counters or session state in always-on files | Move it to tier 3, which keeps prompt caching working |

## Legacy formats and their new homes

| Legacy | New home |
|---|---|
| `.cursor/rules/*.mdc` with `alwaysApply: true` | One-line rules in AGENTS.md, or a hook |
| Agent-requested `.mdc` rules (chosen by description) | Skills |
| Glob-scoped `.mdc` rules | A nested AGENTS.md in that directory, or a skill using Claude Code's `paths` |
| A monolithic CLAUDE.md or AGENTS.md | An AGENTS.md of 60 lines or fewer plus skills. CLAUDE.md becomes the single line `@AGENTS.md` |
| `.github/copilot-instructions.md` | AGENTS.md, which Copilot reads |
| `.windsurfrules` and similar single-client files | AGENTS.md plus skills |
| Instruction routers and registries | Delete them |
| Custom subagent or role definitions | A skill with one reference file per role |
| Procedures stored in memory files or runbooks | A skill, if the procedure is stable and repeated. Otherwise tier 3 |
| Tool registries | Split each tool's entry into the skill that uses it |

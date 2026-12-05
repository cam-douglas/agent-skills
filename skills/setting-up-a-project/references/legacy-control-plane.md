# Migrating a copy of an old control plane

Read this at step 2 of the setup. It applies when a repo carries a copy of an older agent control plane: a folder (often inside a client directory such as `.cursor/`) holding files such as `AGENTS.md`, `INSTRUCTIONS.md`, `SKILLS.md`, `TOOLS.md`, `USER.md`, `STATE.md`, `rules/*.mdc`, `instructions/*.md`, `agents/*.md`, `templates/` and `memory/`.

## Contents
- What to keep
- Where each old file's job went
- What to delete

## What to keep

Keep only content that's specific to the repo. `scripts/find-local-changes.py <copy> <template>` lists the files that differ from the template, and the files the template doesn't have. Anything identical to the template is already covered by the global pack.

## Where each old file's job went

| Old | Its job now |
|---|---|
| The long `AGENTS.md` contract | The global AGENTS.md and the skills. The repo's own AGENTS.md holds project facts only (`writing-agents-md`) |
| `INSTRUCTIONS.md`, `SKILLS.md`, routing rules | The client's skill list plus the AGENTS.md index. Delete them |
| `USER.md` | Lines specific to this repo go in the project's AGENTS.md. Personal preferences that last go under *Directives and preferences* in the machine memory (`recording-memory`) |
| `TOOLS.md` | Commands and tool choices specific to this repo go in the project's AGENTS.md. Tools installed on this machine go under *Tools on this machine* in the machine memory. Procedures become skills or runbooks |
| `STATE.md` | `<repo>/.cursor/STATE.md` |
| `memory/MEMORY.md` and `memories/`, `blockers/`, `blockers-fixed/`, `runbooks/` | `<repo>/.cursor/MEMORY.md`, `BLOCKERS.md`, `DECISIONS.md`, `LESSONS.md` and `memories/`. Do not create a second memory tree. |
| `PROJECT.md` (a project overlay) | The project's AGENTS.md |
| `rules/*.mdc` | Always-on rules become one-line AGENTS.md rules or hooks. Agent-requested rules become skills. Glob-scoped rules become nested AGENTS.md files. The legacy table in `auditing-context-files` covers each case |
| `instructions/` for planning, strategy, subagents, roles and launch | `planning-phased-work`, `shaping-product-strategy`, `delegating-to-subagents`, `running-role-pipeline`, `launch-pipeline` |
| `agents/*.md` (role adapters) | The role references in `running-role-pipeline`, which the installer links in as subagents |
| `templates/` | The assets of `planning-phased-work` and `running-role-pipeline`. The project AGENTS.md template is in `writing-agents-md` |
| `skills/<name>/` | The pack's skills. Skills only this repo uses go in `<repo>/.agents/skills/`, after vetting |
| `hooks.json`, `hooks/`, `cli.json`, `permissions.json`, `.githooks/` | The pack's policy hook and git hooks (`enforcing-rules-in-code`, `committing-safely`) |
| `sandbox.json` | `assets/cursor-sandbox.json`, if the repo uses Cursor's network sandbox |
| `.cursorignore` | Kept, refreshed from `assets/cursorignore` |
| `BOOTSTRAP.md`, bootstrap and preflight scripts | This skill |
| `docs/plans/`, `docs/decisions/`, `docs/blueprints/`, `docs/workstreams/`, `docs/handover/` | They stay where they are |

## What to delete

Once the project content has been carried over, propose deleting the old files through `gating-context-changes`:
- every file the script lists as identical to the template
- the folders that only the template used

The template stays wherever it came from, as the reference.

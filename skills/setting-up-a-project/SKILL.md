---
name: setting-up-a-project
description: Bootstraps a repo for agents, creating AGENTS.md, the .cursor state files, a docs index, secret ignores and git hooks, or migrates an older control plane. Only when the user asks to set up or migrate a repo. Not for one AGENTS.md edit (writing-agents-md) or later state updates (recording-memory).
disable-model-invocation: true
---

# Setting up a project

Give the repo what agents need, and nothing that duplicates the global pack. `scripts/bootstrap.sh` does the scaffolding in one run. It creates only what's missing and never overwrites a file.

Where the repo already has an equivalent, such as a `documentation/` folder, an ADR directory or its own hooks, use that and note the mapping in AGENTS.md. Don't add a duplicate.

## What the bootstrap creates

| Path | From |
|---|---|
| `AGENTS.md` | [assets/project-agents.md](assets/project-agents.md). Fill it in afterwards |
| `CLAUDE.md` | One line: `@AGENTS.md` |
| `docs/README.md` | [assets/docs-readme.md](assets/docs-readme.md), an index of the doc folders. Each folder is created when it's first written to |
| `.cursor/STATE.md`, `.cursor/MEMORY.md`, `.cursor/BLOCKERS.md`, `.cursor/DECISIONS.md`, `.cursor/LESSONS.md`, `.cursor/PROJECT.md`, `.cursor/memories/`, `.cursor/task/`, `.cursor/handover/` | `assets/cursor-STATE.md`, `assets/cursor-MEMORY.md`, `assets/cursor-BLOCKERS.md`, `assets/cursor-DECISIONS.md`, `assets/cursor-LESSONS.md`, `assets/cursor-PROJECT.md`. This is the only skill that creates them. `recording-memory` updates them later and does not create them. |
| `.gitignore` entries | Secret files: `.env*` (except `.env.example`), keys, credential JSON |
| `.cursorignore`, only with `--cursor` | [assets/cursorignore](assets/cursorignore) |
| The git hooks | `enforcing-rules-in-code`'s `install-git-hooks.sh` |
| `.agents/skills/<name>` links | Each stack skill in the pack (`metadata` `scope: project`) whose `detect` paths match the repo, unless this machine already has it globally, plus a `.claude/skills` link so Claude Code sees them. The links point at this machine's pack, so they're listed in `.git/info/exclude` rather than committed |

## Procedure

1. **Inspect the repo:**
   - build files, scripts and CI config
   - existing `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/` or `.claude/`
   - docs folders and `.gitignore`
   - the git hooks path (`git rev-parse --git-path hooks`)
2. **Migrate any old control plane first,** using the section below.
3. **Preview the scaffold** with `sh scripts/bootstrap.sh` from the repo root. Nothing is changed.
4. **Settle the choices with the user:**
   - **Commit `.cursor/` state files?** Usually yes for a solo repo, so work continues across machines. Usually no for a shared repo; then add the state files to `.gitignore`.
   - **Cursor:** pass `--cursor` if they use it. If they also want Cursor's network sandbox, start `.cursor/sandbox.json` from [assets/cursor-sandbox.json](assets/cursor-sandbox.json) and trim the allowlist to the hosts this repo needs.
   - **Gemini CLI:** point its `context.fileName` setting at AGENTS.md (`validating-skill-format` lists each client's files).
   - **Project hook settings:** if the repo needs any, such as extra protected branches, put them in `.agents/policy.json`. Agents can't write that file, so include its contents in the proposal and let the user create it.
5. **List the owner-side controls** from [references/owner-controls.md](references/owner-controls.md) as deferred human actions.
6. **Propose it all as one setup** through `gating-context-changes`. Include the preview output.
7. **After approval:**
   1. Run `sh scripts/bootstrap.sh --apply`, adding `--cursor` if it was agreed.
   2. Fill in AGENTS.md with the repo's real commands, rules and traps (`writing-agents-md`).
   3. Put any repo-specific skills in `.agents/skills/`, and check them with `validating-skill-format`.
8. **Verify:**
   - AGENTS.md is 60 lines or fewer.
   - The three git hooks are in place.
   - A second run of the bootstrap adds nothing.
   - Each client lists the stack skills the repo uses.

## Migrating an old control plane

1. **Find what's project-specific.** Run `python3 scripts/find-local-changes.py <copy> <template>`, where `<template>` is the original the copy came from. It lists files that differ from the template, and files the template doesn't have. "Changed" can also mean the template has moved on since the copy was made, so check each one.
2. **Carry over only the project-specific content,** using the map in [references/legacy-control-plane.md](references/legacy-control-plane.md).
3. **Recover this repo's history.** If the old setup kept one log for several projects, move this repo's entries into its own continuation log.
4. **Propose deleting the copies** through `gating-context-changes`. That covers every file identical to the template, plus the folders only the template used.

## Never

- Copy the global pack's skills or AGENTS.md into the repo.
- Create empty doc folders in advance. The docs README lists them, and each one is created when it's first written to.
- Commit `.env` files or keys while setting up `.gitignore`.

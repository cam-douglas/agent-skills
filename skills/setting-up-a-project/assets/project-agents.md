# AGENTS.md

<One line saying what this repository is, unless its name already says it.> The global rules come from the user's own AGENTS.md. This file holds only what's specific to this repo. Keep it under 60 lines.

## Commands
- Install: `<command>`
- Build: `<command>`
- Test: `<command>`; a single test: `<command>`
- Lint and typecheck: `<command>`

## Rules
- <A hard constraint specific to this repo, one per line. Back it with a hook where you can.>

## Traps
- <Something that looks right but fails: generated files, required env vars, slow suites, ports in use.>

## Conventions
- <Commit and PR rules, naming, and non-functional requirements the code doesn't make obvious.>

## Skills, docs and state
- Skills used only in this repo are in `.agents/skills/`.
- <Optional: an index of large local docs, as `|docs/<area>:{a.md,b.md}|`. Prefer these files over remembered knowledge.>
- Work state is in `.cursor/STATE.md`. Memory, blockers, decisions, lessons and the project note are the matching files in `.cursor/`. Pass logs are in `.cursor/memories/` and open tasks are in `.cursor/task/`. `recording-memory` updates them. `setting-up-a-project` is what creates them.

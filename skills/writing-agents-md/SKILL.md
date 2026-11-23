---
name: writing-agents-md
description: Writes or trims always-on agent files (AGENTS.md, CLAUDE.md, GEMINI.md, nested per-directory AGENTS.md) so they hold only commands, hard rules, traps and a skill index. Use when creating, editing or shortening one, adding monorepo package rules, or making agents use a large set of local docs. Not for SKILL.md files, which is writing-skill-instructions.
---

# Writing AGENTS.md

An always-on file changes behaviour on every request, because agents obey it. Tools a file named were used about 1.6 times per task, against fewer than 0.01 when no file named them. Whatever such a file says, it raised cost by about 20% and added steps. So it holds only actionable facts that the agent can't discover and needs on most tasks.

## What goes in

- **Exact commands:** build, test, run a single test, lint, typecheck, format. Include the flags that aren't obvious.
- **Which tool to use** when there's a choice: the package manager, or the project's script instead of a raw command.
- **Hard constraints,** one line each. Where you can, back each one with code (`enforcing-rules-in-code`) and add "a hook denial is final".
- **Known traps:** things that look right but fail. Examples: generated files that mustn't be edited, env vars that tests need, slow suites, ports in use.
- **Conventions that can't be inferred from the code:** commit and PR rules, non-functional requirements.
- **The skill index** (see below).

Fewer kinds of content work better. Files that used 1–3 categories of instruction beat files that used more, though the differences were small.

## What stays out

- **Overviews, architecture descriptions and directory trees.** They didn't help agents reach the right file any sooner, and repository overviews were among the weakest kinds of instruction.
- **Anything already in the README,** or anything the agent can discover from the code.
- **Procedures only some tasks need.** These go in a skill (`creating-a-skill`).
- **Generated text nobody has reviewed.** Context files written by an LLM lowered success in 5 of 8 settings, mostly by repeating the repository's own docs.

## Procedure

1. **Gather the facts.**
   - Take commands from the build files, the scripts and the CI config.
   - Take constraints from the user and from existing hooks.
   - Take traps from past failures, blockers and runbooks.
2. **Draft with the most important lines first,** since earlier lines are followed more reliably:
   1. one line saying what the file covers
   2. hard rules
   3. commands
   4. traps and conventions
   5. the skill index
   6. precedence, in one line
3. **Cut.** Delete every line that is discoverable, rarely needed or merely descriptive. Aim for 60 lines or fewer. The hard ceiling is 200 lines. Longer files are followed less reliably, and imported files load in full, so imports don't reduce the cost.
4. **Use these as a checklist, not a list of required sections:** overview, build and test commands, code style, testing, security, commit and PR rules, deployment steps, large datasets and gotchas (the sections agents.md suggests). Anything you'd tell a new teammate is a candidate. An overview, if you include one at all, is a single line.
5. **Propose it** through `gating-context-changes`. Don't overwrite the existing file before it's approved.

## The skill index

- **Use a table** with the columns "When the task involves" and "Load", and one row per skill the agent can load itself. Put trigger phrases in the left column.
- **Introduce it with this line:** "Explore the task first, then load the one skill that matches it." This wording worked better than "you MUST invoke the skill".
- **Group past about 20 skills.** Put the rows under domain headings, so the agent picks a group and then a skill (`/maintaining-a-skill-library`).
- **Explicit-only skills get one line:** "If the user types `/name`, follow `skills/name/SKILL.md`. Never start it otherwise."
- **Say where skills live,** for agents that have no native skill support.

## Large doc sets: write an index, not a skill

When agents need a large body of documentation the model wasn't trained on, such as new framework APIs or internal specs:
- Put a compressed index in AGENTS.md that points to the files on disk.
- Tell the agent to prefer retrieving from those files over its pre-trained knowledge.

In one vendor's published test (not independently replicated), an 8 KB index in the form `|dir:{a.md,b.md}` scored 100%. The same docs packaged as a skill scored 79% with an explicit instruction to use it, and 53% without. The index is tier 0, so keep it to a few KB.

## Where the files go

- **Global.** One file for every project, linked into each client by the pack installer.
- **Project.** A repo-root AGENTS.md holds project facts only. New repos get one from `/setting-up-a-project`. To write one by hand, start from that skill's template, `assets/project-agents.md` (installed at `~/.agents/skills/setting-up-a-project/assets/project-agents.md`). Some clients read a different file name, such as `CLAUDE.md` or `GEMINI.md`; add a one-line file for each that imports AGENTS.md. `validating-skill-format` lists which client reads which file.
- **Nested.** In a monorepo, give each package its own AGENTS.md. Agents read the nearest file in the directory tree, so the closest one wins. Some clients also concatenate every file from the repo root down, up to a size cap.

## Checks

- **Length:** 60 lines or fewer, with no overview paragraph.
- **Commands:** every one can be copied and pasted as written.
- **Rules:** every rule is either enforced in code or genuinely advisory.
- **Index:** every skill it lists exists, and every skill the agent can load itself is listed. `validating-skill-format` runs this check.

## Never

- Paste in the README or a directory tree.
- Rely on emphasis like "ALWAYS" or "MUST". State the rule plainly, and enforce it in code if it has to hold.
- Put dates, session state or counters in the file. They belong in tier 3, and they break caching.
- Restate a rule that lives in a skill. Point to the skill instead.

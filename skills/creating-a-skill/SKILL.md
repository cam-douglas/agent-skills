---
name: creating-a-skill
description: Creates a new agent skill end to end, confirming the gap it fills, checking for overlap, scaffolding the folder, drafting it, adding evals, validating it and proposing it for review. Use when asked to write, make or package a skill, or to turn a repeated procedure or correction into one. Not for changing an existing skill, which is improving-skills-from-failures.
---

# Creating a skill

A skill fills one gap the model has, for one repeatable workflow. Curated, focused skills raised pass rates by about 16 points. "Comprehensive" ones added almost nothing, and skills an agent wrote for itself scored worse than having no skills at all. So the agent drafts the skill, and a reviewer decides whether it ships.

## Procedure

1. **Confirm the gap.** Write one sentence saying what the agent gets wrong, or can't do, without this skill.
   - Prefer gaps where a checker can verify the result: formats, exact commands, units.
   - If a strong model already does it well, stop here.
2. **Check for overlap.** Read the skill list.
   - If an existing skill covers half of this or more, extend that one instead (`improving-skills-from-failures`).
   - If two skills will look alike, plan their "Not for" sentences now.
3. **Decide how it's invoked.**
   - **Model-invocable:** the agent loads it when relevant.
   - **Explicit-only:** a workflow the user starts, such as a release or an audit.

   Keep a library to about 20 or fewer model-invocable skills.

   Then decide its scope. A skill tied to a platform only some repos use, such as one hosting provider or database, is a stack skill: add `metadata` with `scope: project` and `detect:` paths, so it's linked only into the repos that use it (`maintaining-a-skill-library`).
4. **Write the evals first:** at least 3 prompts that should trigger the skill, and 1–2 near misses that shouldn't (`evaluating-skills`). Run them before the skill exists to get a baseline.
5. **Scaffold the folder:**
   ```text
   <name>/
   ├── SKILL.md          required
   ├── references/       optional: docs read at one step
   ├── assets/           optional: templates, images, data
   ├── scripts/          optional: code the agent runs
   └── evals/evals.json  tests; never loaded at runtime
   ```
   The folder name must equal the `name` field: lowercase letters, digits and hyphens, up to 64 characters. Prefer a gerund, such as `processing-pdfs` (`validating-skill-format` has the full rules).
6. **Write the name and description** (`writing-skill-descriptions`).
7. **Write the body** (`writing-skill-instructions`).
   - Start with plain markdown instructions. Add a script only where a step must be exact.
   - Include one example of input and output when that shows what success looks like.
   - For a complete small example of a skill, read [references/example-skill.md](references/example-skill.md).
8. **Split detail out** if the body grows past about 200 lines (`linking-context-files`).
9. **Validate the format** (`validating-skill-format`), then run the evals with and without the skill (`evaluating-skills`). Test after each significant change rather than building the whole skill at once.
10. **Propose it** through `gating-context-changes`, with the draft, the eval results and where it will be installed. Don't install it before it's approved.

## Checks

- The first lines of the body name the one workflow and the one gap the skill fills.
- The eval results show it triggers on its own prompts, stays quiet on the near misses, and beats the baseline.

## Never

- Install a skill an agent generated without running its evals and getting it reviewed.
- Write a topic skill, such as "everything about our API". Write the procedure the agent keeps getting wrong.
- Bundle several workflows into one skill. Several focused skills compose better than one large one.

## If…

- …the knowledge is a large set of docs rather than a procedure, put an index in AGENTS.md instead (`writing-agents-md`).
- …the rule must always hold, enforce it in code (`enforcing-rules-in-code`).
- …you're starting from someone else's skill, vet it first (`vetting-third-party-skills`).

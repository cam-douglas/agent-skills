---
name: writing-skill-instructions
description: Writes the body of a SKILL.md as a short procedure the model couldn't infer, with checks, the mistakes that matter, examples and, where a step must be exact, bundled scripts. Use when drafting or shortening a skill's instructions or adding examples or scripts. Not for the name or description (writing-skill-descriptions) or adding reference files (linking-context-files).
---

# Writing skill instructions

When a skill activates, the agent reads its whole body, and the body stays in context for the rest of the session. So write only the procedure the agent can't work out for itself, and keep it compact.

Two findings back this up:
- Step-by-step procedures were the most effective kind of instruction, and overviews among the least.
- Compact and standard-length skills beat detailed ones. Comprehensive skills added almost nothing.

## What to include

- **The procedure the model can't infer,** as numbered steps or as a checklist the agent copies and ticks off.
- **The details a checker will verify:** exact formats, units, field names, commands, file paths and thresholds.
- **Scope and fallback:** where the skill applies, and what to do when it doesn't.
- **Checks:** how to verify the result, and the validate, fix, repeat loop.
- **The 3–5 mistakes** that actually happen.
- **One example of input and output,** when it shows what success looks like better than prose can.
- **Edge cases** that change what the agent should do.
- **For workflows that persist work:** the outputs and their paths, and which state or memory files the skill reads and writes (`recording-memory`).

Leave out anything a strong model already knows (what git is, how to write Python), along with background, motivation and history.

## Skeleton

The body has no required format, but this skeleton works:

```markdown
# <Title>
<one or two sentences: the core rule or the outcome>
## Procedure      numbered steps, or a checklist the agent copies and ticks off
## Checks         how to verify: validate, fix, repeat
## Never          the 3–5 mistakes that matter
## If…            conditional pointers to references/, assets/ or other skills
```

## Match freedom to risk

| If the step is | Write |
|---|---|
| A judgement call | Prose: the goal, the criteria and the tradeoffs |
| A preferred pattern that can vary | A template or an example to adapt, kept in `assets/` |
| Fragile, or it must be exact | "Run exactly this": a literal command, or a script in `scripts/` |

## Size

- The spec limit is under 500 lines and 5,000 tokens. Aim for 50–200 lines and under about 2k tokens.
- Past about 200 lines, move case-specific detail to `references/` and point to it with conditional pointers (`linking-context-files`).

## Scripts

Bundle a script when a step must be deterministic, or when it would be long and error-prone as prose, and tell the agent to run it. Before writing one, read [references/scripts.md](references/scripts.md).

## Checks

- Every step is an action, and every check can be run or observed.
- Nothing in the body could be found in the repo or is general knowledge.
- Read the body cold, as the agent would. You should be able to follow it without this conversation.

## Never

- Write an overview where a procedure belongs.
- Repeat content that lives in another skill or file. Point to it instead.
- Leave a pointer without saying when to follow it.

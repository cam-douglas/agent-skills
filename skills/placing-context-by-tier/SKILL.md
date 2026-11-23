---
name: placing-context-by-tier
description: Decides which tier a piece of agent context belongs in, from always-on files and the skill list down to skill bodies, reference files, scripts and project state, and checks each tier's token budget. Use when deciding where a rule, fact or procedure should live, or when estimating per-request context cost. Not for writing an AGENTS.md itself, which is writing-agents-md.
---

# Placing context by tier

Put each fact in the latest tier that still gets it read when it's needed. Anything placed in an earlier tier costs tokens on every request that doesn't need it.

## The tiers

| Tier | Where | Loaded | Budget | Holds |
|---|---|---|---|---|
| 0 | Global and project `AGENTS.md`, plus files that import it (`CLAUDE.md`, `GEMINI.md`) | Every request | ≤60 lines each, about 1.5k tokens combined | Facts needed on most tasks that the agent can't discover: exact commands, required tools, hard constraints, known traps, the skill index |
| 0 | The skill list: each skill's name and description, added by the client | Every request | 50–100 tokens per skill, descriptions of 200–400 characters, and about 20 or fewer skills the agent can load itself | When to use each skill, and when not to |
| 1 | `SKILL.md` body | When a task matches the description, and then for the rest of the session | Under 500 lines and 5k tokens. Ideally 50–200 lines and under 2k tokens | The procedure: steps, checks, gotchas, conditional pointers |
| 2 | `references/`, `assets/` | When a specific step needs them | Any size, one topic per file | Detail, templates, lookup data |
| 2 | `scripts/` | When run | Only the output counts | Deterministic operations |
| 3 | `.agents/STATE.md`, `.agents/memory/`, `~/.agents/memory/` and `docs/`: logs, blockers, runbooks, decisions | Only when resuming or searching | Never loaded automatically | State and history. These are data, not instructions |
| – | Hooks, permissions, CI | Never; they run instead | 0 tokens | Rules that must always hold |

Tiers 0–2 follow the Agent Skills spec's progressive disclosure: discovery (name and description), activation (the body), then execution (files and scripts, as needed).

## Procedure

Ask these questions in order for each rule, fact, procedure or document:

1. **Must it hold on every action, whatever the agent decides?** Enforce it in code (`enforcing-rules-in-code`), then state it once, in one line, in tier 0.
2. **Can the agent discover it** from the README, the code, the build files, `--help` or the directory tree? Leave it out.
3. **Is it needed on most tasks?** If so, tier 0. If not, it belongs in a skill.
4. **Inside a skill, how often is it needed?**
   - every time the skill runs: the `SKILL.md` body
   - at one step, or in one case: `references/` or `assets/`, with a conditional pointer at that step
   - it must be exact or deterministic: `scripts/`
5. **Is it history or state?** Tier 3. The agent writes it and reads it only when resuming or searching.
6. **Is the tier over budget?** Move detail down a tier, or delete it.

## Session economics

- **Once read, a file stays in context until compaction.** Agents don't read "per turn"; everything they read builds up. After the first turn, no read is free.
- Keep skill bodies short, and read a reference only at the step that needs it.
- Hand heavy exploration, such as wide searches or reads across many files, to a subagent that returns a summary of about 1–2k tokens.
- Keep tier 0 fixed within and across sessions so prompt caching keeps working. Keep dates, counters and session state out of it.
- **Length and position cost accuracy.**
  - Accuracy falls as input grows, even on simple tasks, and distractors make it worse. A focused input of about 300 tokens beat the full input of about 113k.
  - Models make the least use of information in the middle of a long context.
  - Earlier instructions are followed more reliably than later ones.

  So put the most important rules first, and keep the total short.

When you need the evidence behind any of this, to justify a recommendation or weigh a tradeoff, read [references/evidence.md](references/evidence.md).

## Checks

- Estimate tokens as words × 1.33, or characters ÷ 4.
- Each request pays for the always-on files plus the skill list. Aim for about 1.5k tokens of always-on files.
- Reaching any procedure takes at most two reads after the skill list: `SKILL.md`, then one reference.

## Never

- Put overviews, directory trees or README content in tier 0.
- Load state or logs automatically.
- Keep a fact in two tiers. It has one home (`linking-context-files`).

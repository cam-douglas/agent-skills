# Routing baseline

Compare each new routing run of this pack against this baseline. Replace the baseline whenever a run with the final descriptions beats it.

## Method

- **Fresh session.** Each run uses a fresh agent with no other context.
- **What it routes.** The agent routes every eval query from the pack's model-invocable skills, stack skills included, as in a repo that uses both stacks: 92 cases, of which 64 should trigger a skill and 28 are near misses.
- **What it sees.** The skill list as a client shows it: the pack's 20 model-invocable skills plus 9 skills from outside the pack, as distractors.
- **Setup.** Build the prompt with `python3 scripts/route_eval.py prompt <pack> --extra <other skill folders>`.

## Baseline, November 2026, final descriptions

| Model tier | Correct | Near misses kept quiet |
|---|---|---|
| Largest | 90/90 | 25/25 |
| Mid-size | 90/90 | 25/25 |
| Smallest | 87/90 | 25/25 |

After the session hooks, lessons and stack scope (2026-11-23, 92 cases): smallest model 88/92, near misses 28/28. The four misses are the borderline cases below.

The first versions of the descriptions scored 83/90 on the smallest model. Sharpening nine "Not for" sentences raised it to 87.

## Known borderline cases

- **A request to record a decision** can go to another installed skill that also claims decision records or ADRs. That's shadowing from outside the pack. Fix it in whichever description shouldn't own decisions.
- **On the smallest model only, some cases vary between runs:**
  - "The agent keeps ignoring our docs" can go to `writing-agents-md` or `improving-skills-from-failures`.
  - "Independent review of auth changes" can go to `delegating-to-subagents` or `running-role-pipeline`.
  - A repeated correction can go to `improving-skills-from-failures` or `enforcing-rules-in-code`.
  - "Evals for a skill dropped after an edit" can go to `evaluating-skills` or `improving-skills-from-failures`.

  Either answer in each pair is defensible. Count a change as a regression only if a case that used to pass now fails on every model.

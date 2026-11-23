---
name: evaluating-skills
description: Designs and runs evals for agent skills and context files (trigger prompts, near misses, with-and-without runs on each model) and records the results. Use when testing a new or changed skill or context file, checking routing, or comparing models. Not for fixing a skill after a regression (improving-skills-from-failures) or checking format (validating-skill-format).
---

# Evaluating skills

A skill is only better if the agent loads it on the right tasks, ignores it on the wrong ones, and does the task better with it than without it. Measure all three, and judge by results, never by reading the skill.

## The eval file

Each skill has `evals/evals.json`, an array of cases. Start from [assets/evals.template.json](assets/evals.template.json).

- **At least 3 cases that should trigger the skill,** worded the way users actually ask, including indirect phrasings.
- **1–2 near misses that shouldn't trigger it.** These are requests that share words with the skill but belong to a sibling skill, or to no skill. Name the sibling in `expected_behavior`.
- **Make every `expected_behavior` item observable:** a file created at a given path, a command run or not run, a question asked or not asked.
- **Always-on files use the same format.** Set `"skills": []`, and write cases that exercise the file's rules.

## Procedure

1. **Baseline.** Run every case in a fresh session without the skill, or with its previous version.
2. **Treatment.** Run every case in a fresh session with the skill installed. Sessions must be fresh: anything already read stays in context and contaminates the next case.
3. **Record, for each case:**
   - whether the skill triggered
   - whether each `expected_behavior` was met
   - tokens and steps, if the client reports them
4. **Repeat on every model you use,** because results differ by model. When outcomes vary, run each case at least 3 times.
5. **Score:**
   - **Recall:** the cases that should trigger did.
   - **Precision:** the near misses stayed quiet.
   - **Behaviour:** pass rate compared with the baseline.
   - **Cost:** the change in tokens and steps.
6. **Write the results** to the skill's `evals/results.md`, starting from [assets/results.template.md](assets/results.template.md). Include the date, model, client, the skill's version (for example a git commit), the scores, and each failure with a transcript excerpt.
7. **Accept the skill or the edit only if all of these hold:**
   - every should-trigger case triggers
   - no near miss triggers
   - behaviour is at least as good as the baseline
   - any rise in cost is justified

   Send failures to `improving-skills-from-failures`.
8. **Re-run the whole set after every change** to the skill, to its siblings' descriptions, or to the always-on file.

## Running cases

- **Harness.** If your client has an eval harness, use it. Check what it offers.
- **Manually.** Otherwise, run each query in a fresh non-interactive session (most agent CLIs have a headless or print mode) and read the transcript.
- **Routing across a whole library.** Run `python3 scripts/route_eval.py prompt <library-root>` to write a routing prompt: the skill list plus every eval query.
  1. Give the prompt to a fresh session in each client you use. Most have a headless mode.
  2. Save the JSON reply.
  3. Score it with `python3 scripts/route_eval.py score <library-root> <reply.json>`.

  `python3 scripts/route_eval.py lexical <library-root>` is a free, deterministic stand-in for catching regressions between runs. Neither replaces real runs. Compare each routing run with [references/routing-baseline.md](references/routing-baseline.md), and update that file when a run sets a new baseline.

## Never

- Judge a skill by reading it. Run it.
- Test only in the session where the skill was written.
- Count a pass on one model as a pass on every model.
- Delete or weaken a failing case to make the set pass.

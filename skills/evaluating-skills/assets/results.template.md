# Eval results: <skill-name>

Append a new run section each time. Never overwrite earlier runs.

## Run YYYY-MM-DD · <client> · <model> · skill version <git commit or hash>

| Case (query, shortened) | Should trigger | Baseline: triggered / behaviour | With skill: triggered / behaviour | Tokens or steps, baseline → with |
|---|---|---|---|---|
| | yes | – / 1 of 3 | yes / 3 of 3 | |
| | no | – / – | no / – | |

**Scores**

| Measure | Result |
|---|---|
| Recall: should-trigger cases that triggered | <n> of <n> |
| Precision: near misses that stayed quiet | <n> of <n> |
| Behaviour pass rate | <baseline %> → <with-skill %> |
| Cost change | <+/- tokens or steps> |
| Repeats per case | <n> |

**Failures**

<For each failure: the case, what happened, and a short transcript excerpt.>

**Decision:** accept / fix (proposal link) / revert

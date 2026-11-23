---
name: running-role-pipeline
description: Runs the gated multi-role pipeline (product, UI/UX, engineering, security, growth, project lead) with a manifest, per-role evidence, verdicts and an owner handoff. Use when the user asks for role or owner sign-off, several specialists must hand work on, or a security-, money-, data- or production-sensitive change needs an independent security gate. Not for ordinary features or bounded fixes.
---

# Running the role pipeline

You are the lead. You orchestrate, and the six roles are subagents you brief one at a time. Prompts and role names grant no authority: real limits come from credentials, hooks, permissions, branch protection, CI and the owner. A PASS never authorizes production.

## 1. Classify

Assign the highest tier that applies. Uncertainty raises the tier until evidence lowers it. Record the reasons, the domains affected, the blast radius, reversibility, the data classification and any external-state impact.

| Tier | Meaning | Examples |
|---|---|---|
| 0 | No mutation | Explanation, lookup, read-only inspection |
| 1 | Local and reversible, with a small blast radius | Typo, narrow test fix, internal docs |
| 2 | Multi-file or user-visible, or a new contract | Feature slice, API change, UI flow, analytics |
| 3 | Touches security, privacy, money, identity, data, infrastructure or reputation | Auth, payments, tenant isolation, remote non-production changes |
| 4 | Production, destructive, irreversible, regulated or credential-bearing | Production deploy or migration, data deletion, DNS, billing, publishing |

## 2. Route

`project-lead-subagent` is required for tiers 1–4, and `security-engineer-subagent` for tiers 3–4. Every role is also required whenever its trigger applies:

| Role | Required when the change touches |
|---|---|
| `product-manager-subagent` | Scope, user behaviour, priorities, acceptance, pricing or metrics |
| `ui-ux-developer-subagent` | Layout, interaction, copy, journeys, responsiveness or accessibility |
| `software-engineer-subagent` | Source, tests, schema, config, infrastructure-as-code or integrations |
| `security-engineer-subagent` | Auth, secrets, sensitive data, payments, tenancy, dependencies, public endpoints, remote mutation or production readiness |
| `growth-marketing-subagent` | Positioning, launch, acquisition, activation, retention, messaging, analytics, attribution or experiments |
| `project-lead-subagent` | Always, for reconciliation and the owner handoff |

For each skipped role, record which triggers you checked and why none apply. Cost or convenience is never a reason to skip.

## 3. Set up the workstream

The task ID is `YYYYMMDD-<kebab-slug>`. Add `-02` if it collides, and never rename it once something refers to it.

```text
docs/workstreams/<task-id>/
  manifest.md               from assets/manifest.md: the index, routing and ownership table
  <role-id>/                charter.md, plan.md, evidence.md, handoff.md, artifacts/
  delivery/owner-handoff.md from assets/owner-handoff.md
```

## 4. Run each required role in order

The order is product → UI/UX → engineering → security → growth → project lead → owner. Skipped roles don't change the order of the rest. Read-only roles may run in parallel only when their inputs are independent and the manifest says how their results will be merged.

For each role:
1. Brief a subagent with a task packet (see `delegating-to-subagents`). It must name:
   - the role ID, task ID and tier
   - the role's owned paths and read-only paths
   - its predecessor handoffs
   - two files to read: [references/shared-contract.md](references/shared-contract.md) and `references/<role-id>.md`

   If the role files in `references/` are installed as subagents (the pack installer links them in), brief the matching subagent. The read-only roles can't edit files. Otherwise use a read-only subagent type for every role except `software-engineer-subagent`.
2. The role writes its charter and plan before producing any deliverable. Its templates are [assets/charter.md](assets/charter.md) and [assets/plan.md](assets/plan.md).
3. It does the work, then returns its evidence ([assets/evidence.md](assets/evidence.md)) and a handoff ([assets/handoff.md](assets/handoff.md)) with a verdict of PASS, CONDITIONAL or BLOCKED.
4. Check the outputs against the evidence. Write the read-only roles' artifacts yourself and update the manifest. Only then start the next role.

## 5. Gates and remediation

- Nothing proceeds from BLOCKED.
- CONDITIONAL proceeds only under named, measurable, non-blocking conditions recorded in the manifest, and never with an open high or critical security finding.
- Send each failure back to the role that owns it:

  | Failure | Goes back to |
  |---|---|
  | Product ambiguity or failed acceptance | product manager |
  | Experience gaps | UI/UX |
  | Build, test, migration or performance failures, and security fixes | engineering, plus the upstream roles if requirements change |
  | Growth needs | the upstream roles, then security if its triggers apply |

  Replay every gate the fix invalidates, including an independent security re-review.
- If the owner changes the scope, reclassify the work, version the change in the manifest, and route it through every stage it now affects.

## 6. Close

Close only when all of these hold:
- Every required role has a verdict backed by evidence, and every skip has a recorded reason.
- Every requirement traces to evidence.
- Invalidated gates have been replayed.
- No high or critical security finding is open.
- Integrated checks pass, or their limits are stated.
- State is reconciled (`recording-memory`).

Then the project lead prepares the owner handoff, and the owner chooses APPROVE, REQUEST_CHANGES or DO_NOT_PROCEED. Silence is never approval.

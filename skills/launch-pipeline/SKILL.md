---
name: launch-pipeline
description: Runs the complete product delivery lifecycle from one parent agent, covering intake, strategy, phased planning, role gates, remediation and closure. Only when the user invokes /launch-pipeline or explicitly asks for this named lifecycle. Natural requests to plan, strategize, build or resume use the matching skill instead.
disable-model-invocation: true
---

# Launch pipeline

One parent agent runs the whole lifecycle and owns the shared state. It loads only the skills that the selected mode needs.

## 1. Intake

Extract these from the request and the repository:
- the idea or change
- the target user and problem
- the desired outcome and what success means
- constraints, exclusions and references
- platform, environments, integrations and delivery target
- safety, privacy, security, legal, budget, timing and production constraints
- decisions the owner has already made

Fill gaps from evidence first. Where it's safe, make a reversible assumption. Ask only about strict blockers or consequential decisions, all together in one question. Use the client's question tool if it has one, and never ask the user to open or run individual instruction files.

## 2. Pick one mode

| Mode | Load | Start from |
|---|---|---|
| New idea or product | `shaping-product-strategy`, then `planning-phased-work`. Add `running-role-pipeline` if roles or release gates apply | The blueprint, then phase 0 |
| Major feature or migration | `planning-phased-work`. Add strategy only if product, market or architecture assumptions need rechecking, and roles when the work spans domains | A repository and architecture audit |
| Resume | `recording-memory` | `.agents/STATE.md`, the active plan, the manifest, the current role's charter and plan, the latest handoff and the blockers. Resume at the recorded gate, and don't redo finished work without new evidence |
| Remediation | `running-role-pipeline` | The blocking verdict and finding IDs. Route each finding to the role that owns it, invalidate the gates after it, fix, and re-verify independently |
| Closure | `planning-phased-work` (closure) and `running-role-pipeline` (step 6) | Project-lead reconciliation, the final checklist and the owner handoff |

If the repo has no AGENTS.md or `.agents/` folder yet, suggest `/setting-up-a-project` first.

## 3. Activation summary

Before planning or executing anything, show one summary:
- the mode
- the objective and its provisional tier
- the skills to load
- required and skipped roles, with reasons
- the artifacts you expect to produce
- the owner decisions needed
- the next gate

## 4. Plan, then build

In a read-only session (plan or ask mode), present a reviewable plan and wait for approval. If the user has already authorized implementation, don't add another approval step.

Approving the plan covers local work only. These still need explicit authorization for the specific action:
- production deploys
- publishing
- spending
- secrets
- remote database changes
- destructive operations
- accepting a risk

## 5. Execute

A new idea goes through these steps in order:
1. Classify the work: task ID `YYYYMMDD-<slug>` and tier.
2. Write the workstream manifest, if roles apply.
3. Write the blueprint.
4. Plan and build phase 0.
5. Have each role write its charter and plan.
6. Run the roles in dependency order. Write each handoff before the next role starts.
7. Build one implementation phase at a time.
8. Run the remediation loops.
9. Close.

Keep going until the work is done, a strict blocker appears, or there is a real decision for the owner to make.

## Outputs

Create only what the mode needs:
- blueprints in `docs/blueprints/`
- plans and the final checklist in `docs/plans/`
- decisions in `docs/decisions/`
- workstreams and the owner handoff in `docs/workstreams/<task-id>/`
- state and memory wherever `recording-memory` puts them

## Done when

- The skills you activated are recorded under *Active skills* in `.agents/STATE.md`.
- Each formal role has a charter, plan, evidence and handoff, or a recorded skip.
- Remediation loops are closed, and invalidated gates have been replayed.
- Integrated checks pass, or their limits are stated.
- No high or critical security finding is open.
- Plans, state and blockers match reality.
- The final checklist holds only human-only work.
- The owner's decision is recorded. Never infer it.

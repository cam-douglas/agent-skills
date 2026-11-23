---
document: final_implementation_checklist
status: open
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# Final implementation checklist

List only what remains. Never include secret values.

## Completion declaration
- [ ] Every planned phase of agent-executable work is implemented.
- [ ] All available automated validation passes.
- [ ] Anything unverified is listed below.

## Unverified or open items
| Item | Impact | Evidence so far | Action needed | Owner |
|---|---|---|---|---|

## Role and gate closure
Fill this in only if the role pipeline was used.

| Role | Required or skipped | Final verdict or skip reason | Handoff |
|---|---|---|---|

- [ ] Every BLOCKED verdict was fixed and independently re-verified.
- [ ] The owner handoff links every required gate and every residual risk.

## Environment variables still without values
| Name | Provider | Destination | Why it's needed | Supplied? | How to verify |
|---|---|---|---|---|---|

## Human-only actions
| Action | Platform | Why the agent can't do it | Evidence of completion |
|---|---|---|---|

Group the actions under these headings:
- deployment
- DNS and domains
- OAuth and identity
- database and storage
- APIs, webhooks, email, payments, analytics and other providers

## Smoke tests once those actions are done
- [ ] Health check and the primary user journey
- [ ] Sign-in and permissions
- [ ] Data persistence and migrations
- [ ] Integrations and webhooks
- [ ] Errors, logs, alerts and rollback
- [ ] Security, privacy, accessibility and performance acceptance

## Owner decision
- [ ] The owner approved the handoff, or the changes they requested are recorded.

## Proof that everything else is done
The plans, the commands that were run, and the build or deploy evidence.

# Reconciliation and readiness checklist (project-lead-subagent)

Open at steps 5-7. Outputs: `artifacts/reconciliation-report.md`, `readiness-report.md`, residual-risk register, proposed state updates.

## Reconciliation order
Owner intent -> scope -> requirement IDs -> acceptance criteria -> approved changes -> artifacts -> evidence. Flag any link that is stale, contradictory, duplicated or unsupported.

## Manifest audit
Tier correct | required roles all run | each skip valid and current | ownership clear | dependency order respected | affected gates replayed after every loop-back.

## Readiness matrix (one row per area: status, evidence link, owner)
Product | design | implementation | security | growth | accessibility | privacy | reliability | analytics | deployment | rollback | documentation | support

## Status ladder (never collapse)
implemented -> verified -> ready -> deployed -> owner-approved

## Residual-risk register
Residual risk and debt | operational owners | env-var names (never values) | permissions | human-only actions | production boundaries

## Loop-back rule
Send each gap to the accountable role. Require the affected gates to rerun. Never override a specialist verdict. Never waive a high or critical security finding.

## State and memory proposals
Reconcile proposed updates to state, memory, blockers and preferences so the lead can write them. Reject anything unevidenced.

## Owner handoff (`delivery/owner-handoff.md`)
Decision requested and its consequences | verified evidence | residual risk | human-only actions. Phrase asks precisely; never imply approval. Silence is not an answer.

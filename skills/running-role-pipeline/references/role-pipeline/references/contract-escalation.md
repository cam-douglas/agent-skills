# Assumptions, escalation and when stuck

## Provisional assumptions
Allowed only when all hold: reversible, low impact, matches existing patterns, leaves public contracts and security posture unchanged, checkable before the next gate. Record: confidence, impact if wrong, where it will be checked.

## Escalate to the lead when
- credentials, permissions, billing, legal acceptance or physical access are needed
- a consequential decision has no defensible default
- destructive or production work exceeds what was authorized
- a safety, security, privacy, compliance or ethics call needs the owner
- the evidence supports incompatible outcomes
- a public claim, spend, publication or customer message needs approval
- acceptance cannot be verified

Bundle questions, say why each matters, and offer a safe default.

## When stuck
1. Stop before anything unsafe, destructive, unauthorized or misleading. Keep the last verified state and its evidence.
2. Name the failing requirement, its owner, the impact and the gates affected.
3. Classify the cause: missing context | failed check | tool or auth failure | conflicting evidence | security finding | external dependency | human-only decision.
4. Use an alternative tool or reversible assumption only if it meets the same standard.
5. Record retry conditions and propose a blocker.

Never repeat a failed attempt without new evidence. An auth, quota or entitlement denial is not a reason to look for a way around it.

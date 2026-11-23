# Proposal: <short title>

Status: PROPOSED | APPROVED | REQUEST_CHANGES | REJECTED | APPLIED | REVERTED
Proposer: <agent or session> · Reviewer: <name> · Date: YYYY-MM-DD

## Change

| File | Action (add, edit, delete, move) | Tier | Summary |
|---|---|---|---|

<The diff, or the full new text for a new file.>

## Why

<The observed failure, audit finding or request, with evidence: a transcript excerpt, an eval result or a measurement.>

## Expected effect

<What should improve, and which eval cases will show it.>

## Cost

- Tier 0: <+/- tokens per request>
- Tier 1: <+/- tokens when the skill loads>

## Risk

<What could break: routing of sibling skills, other clients, hooks.>

## Verification

The verifier fills this in.

| Check | Before | After |
|---|---|---|
| Format check (`validating-skill-format`) | | |
| Eval recall, with near misses quiet | | |
| Eval behaviour pass rate | | |
| Review checklist | | |

## Rollback

<How to undo the change.>

## Decision

<APPROVE | REQUEST_CHANGES | REJECT>, by <reviewer>, <date>: <reason>

## Outcome

<Applied on <date>. Re-run results. Anything learned.>

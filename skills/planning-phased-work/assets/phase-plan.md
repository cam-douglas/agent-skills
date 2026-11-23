---
plan: phase_<N>_<slug>
status: draft            # draft | active | verified
created: YYYY-MM-DD
updated: YYYY-MM-DD
owner: <lead agent or person>
previous: <path to the previous plan, or none>
workstream: <docs/workstreams/<task-id>/manifest.md, or none>
---

# Phase <N>: <title>

## Objective
What this phase delivers, and how it moves the project toward its end state.

## Starting point
The entry criteria, the evidence inherited from the previous phase, and a short audit of the current state.

## Scope
What's in scope, the explicit non-goals, and the files, paths and systems affected.

## Architecture and dependencies
The components this phase touches, and what it depends on: earlier phases, services, decisions.

## Assumptions, risks and decisions
For each assumption, say why it's safe to make. For each open decision, give the default you will use.

## Supporting documents
The documents this phase creates or updates, with their exact paths.

## Tasks
List them in dependency order. For each task, give its objective, dependencies, files or systems, notes, how it will be verified, and its status.

## Roles and delegation
Fill this in only when `running-role-pipeline` is active. List every role, whether it's required or skipped, and why.

| Role | Required or skipped | Reason | Predecessor | Owned paths | Gate evidence | Status |
|---|---|---|---|---|---|---|

## Validation
| Requirement | Check | Expected evidence | Status |
|---|---|---|---|

Include security, privacy, reliability, accessibility and performance checks where they apply.

## Environment variables
| Name | Purpose | Scope | Needed by phase | Source | Status |
|---|---|---|---|---|---|

Names only, never values.

## Deferred human actions
| Action | Why the agent can't do it | Needed by phase | Blocking now? | Final-checklist section |
|---|---|---|---|---|

## Rollback
How to undo this phase if it fails.

## Acceptance criteria
- [ ] …

## Completion evidence and deviations
Fill this in when the phase closes. Record the commands that were run and their results, any changes from the plan, the risks that remain, and follow-ups.

## Next plan prompt
> Read `docs/plans/phase_0_foundations_plan.md`, this completed plan and its evidence, any open blockers and relevant decisions, and the current repository. If the role pipeline is active, also read the workstream manifest and the role handoffs. Confirm that this phase, and every required role gate, is verified. Then write exactly one plan, `docs/plans/phase_<N+1>_<slug>_plan.md`, using the planning-phased-work template. Derive it from the phase-0 map and the verified current state. Carry forward unmet requirements, and defer non-blocking human actions to the final phase. Don't implement it until it's written.

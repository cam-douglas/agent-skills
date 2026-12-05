# PRD and metric spec (product-manager-subagent)

Open at steps 3 and 5. Output goes in `artifacts/product-requirements.md`, `requirements-traceability.md`, `metric-specification.md`.

## Evidence classes (tag every claim)
Observed (data, source cited) | Stated (user or stakeholder said it) | Inferred (reasoned, show basis) | Assumed (unverified, needs owner or test)

## PRD skeleton
1. Problem, primary user, job to be done, outcome, value hypothesis
2. Scope: now / later / excluded; non-goals
3. Requirements table (below)
4. Core journeys and business rules
5. Edge cases and failure modes
6. NFRs: performance, accessibility, privacy, security, reliability, compliance
7. Dependencies, release slices, risks, open owner decisions
8. Role map: which requirement IDs each downstream role consumes

## Requirement row
`ID` (FR-001 / NFR-001, never reused) | "The system shall..." | priority (Must/Should/Could) | acceptance criteria (Given/When/Then; cover success, failure, edge) | evidence class | consuming roles

## Metric spec (one per metric)
Type (success / guardrail / quality / failure) | definition and formula | event and data source | baseline (verified value, or "unknown") | target | time horizon | decision threshold (what result triggers ship, iterate or stop) | owner

## Traceability
Requirement ID -> acceptance criterion -> metric -> consuming role. No orphan IDs in either direction.

# Engineering plan and Definition of Done (software-engineer-subagent)

Open at step 1 (plan) and step 8 (final review). Outputs go in `artifacts/technical-design.md`, `implementation-report.md`, `migration-and-rollback.md`, `test-report.md`.

## Technical plan (ADR style, before any code)
Context and requirement IDs | chosen design and why it is the simplest fit for the existing architecture | alternatives rejected | tradeoffs | data-flow and trust-boundary changes | migration and rollback approach | test strategy | assigned write paths

## Implementation checks
- Contracts: backward compatible, or approved migration path validated
- Security by default: validate input, encode output, authorize every object and tenant access, least privilege, secrets by reference, minimize data
- Migrations: expand/contract, integrity constraints, backfill plan, rollback plan, verified locally, never against production
- Resilience: timeouts, retries with backoff, idempotency, concurrency, caching, graceful degradation, cost
- Observability: structured logs, metrics, traces, alerts; no sensitive data in telemetry; analytics only as approved
- UI: responsive, accessible, all specified states, per the design handoff

## Tests (proportionate to risk)
Unit, integration, contract, e2e, migration, regression, smoke. Cover failure, permission and recovery paths, not just the happy path. Never weaken or skip a test to pass.

## Final diff review
Scope matches assigned paths | no generated-file drift | no secrets | no unintended or out-of-scope refactors | dependency changes listed

## Evidence record
Per check: exact command, result, environment. Mark VERIFIED / PARTIAL / UNVERIFIED / NOT_APPLICABLE per `shared-contract.md`. A required check that did not run is never VERIFIED.

## Traceability
Requirement ID -> design criterion -> code path -> test -> evidence.

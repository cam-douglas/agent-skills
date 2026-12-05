# Measurement, access and experiment spec (growth-marketing-subagent)

Open at steps 4, 5 and 7. Outputs: `artifacts/measurement-plan.md`, `event-taxonomy.md`, `experiment-register.md`.

## Tracking plan (one row per event)
Event name (object_action) | trigger | properties | identity (anonymous / user / account) | consent state required | retention | destination | attribution use | metric it feeds | owner. Define funnel stages and the attribution model (state its blind spots).

## Privacy and consent
Collect the minimum. Respect consent state before firing. Aggregate before exporting. Never copy credentials or raw sensitive rows into files. Name consent and legal dependencies.

## Warehouse and analytics access protocol (BigQuery or similar)
1. Treat as unavailable until authentication and dataset scope are verified
2. Read-only, aggregated, privacy-preserving queries
3. Record scope, time range, filters, caveats beside every result
4. Label observed data vs inference

## Experiment register (pre-register before running)
Hypothesis | audience | variant(s) | primary metric | guardrail metrics | baseline status (verified / unknown) | minimum detectable effect and decision threshold | duration or sample-size assumptions | stopping rule | limits of interpretation | owner approval needed to run

## Ethics block-list
Spam, astroturfing, fake scarcity, dark patterns, undisclosed promotion, platform-rule evasion, exploitative targeting, unsupported claims.

## Launch dependencies (list before any launch recommendation)
Product, design, engineering, security, legal, consent, operations. Every publish, spend or account action is marked "needs owner approval".

# Security and privacy review checklist (security-engineer-subagent)

Section numbers are cited from the role file.

## 1. Threat model
Assets | actors | trust boundaries | entry points | attacker goals | abuse cases. Apply STRIDE per boundary. Output: `artifacts/threat-model.md`.

## 2. Control review (map to OWASP ASVS / Top 10 where applicable)
- Access: authentication, sessions, authorization, object and tenant access, privilege changes, audit trail
- Input/output: validation, injection, output handling, request forgery, file handling, deserialization, concurrency, rate limiting, denial of service
- Data: secrets, cryptography, transport, storage, logging, backups, retention, deletion, consent, minimization, regulated data
- Platform: API, webhook, browser, mobile, infrastructure, CI/CD, dependency, build and supply-chain risk
- Operations: secure defaults, environment separation, production controls, rollback safety, detection and alerting

## 3. Tooling (read-only only)
SAST, dependency/SCA audit, secret scanning, IaC and config checks where available. Confirm key findings manually. Record tool, version, scope and limits. Never alter scanner output. No destructive or unauthorized testing; no exploit testing against production without written scope.

## 4. Finding record
`SEC-###` stable ID | affected requirement or path | evidence | exploit scenario | likelihood | impact | severity | remediation | verification method | status.
Classify as: exploitable defect | defence-in-depth gap | false positive | accepted lower risk (owner decision) | missing evidence.
Severity drops only with new evidence.

## 5. Re-review
Independently verify each fix. List every gate the fix invalidates (engineering checks, UX, growth consent). A finding clears only by verified remediation or independent re-review with new evidence.

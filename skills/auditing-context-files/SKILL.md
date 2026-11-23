---
name: auditing-context-files
description: Audits a whole set of agent context files (always-on files, rules, skills, hooks) against the tier model and produces measured, ranked change proposals without editing anything. Only when the user asks for an audit or a full review of their agent instructions. Not for editing one known file, which is writing-agents-md or writing-skill-instructions.
disable-model-invocation: true
---

# Auditing context files

Measure first, then propose. The audit itself changes nothing; each finding becomes a small proposal for `gating-context-changes`.

## Procedure

1. **Take an inventory** of every file an agent can load. Record each file's tier and size: lines, words, and tokens (estimate words × 1.33).
   - **Always-on:**
     - global and project `AGENTS.md` and `CLAUDE.md`, including copies further up the directory tree that also load
     - `GEMINI.md`
     - `.cursor/rules/*.mdc` with `alwaysApply: true`
     - `.github/copilot-instructions.md` and `.windsurfrules`
     - every file pulled in by an `@import`, since imports load in full
   - **Skill list:** every skill's description, for each client.
   - **Skills:** their bodies, references, assets and scripts.
   - **State and memory files,** and whether anything loads them automatically.
   - **Enforcement:** hooks, permissions and CI checks.
2. **Measure the cost per request:**
   - the always-on total
   - the skill-list total
   - the number of reads needed to reach each procedure (aim for two or fewer after the skill list)
3. **Find problems,** using the checklist in [references/findings.md](references/findings.md).
4. **Map legacy formats to their new homes,** using the table in the same file.
5. **Rank the findings by impact times confidence,** putting per-request token savings and failure risk first.
6. **Write the report** from [assets/audit-report.md](assets/audit-report.md). It contains:
   - the inventory
   - the measurements
   - each finding, with its evidence as file and line
   - the proposed changes, in order, each small enough for one proposal
7. **Stop.** Hand the report to the user. Once they choose which changes to pursue, propose them one at a time through `gating-context-changes`.

## Never

- Edit files during the audit.
- Report a finding without the file and line it comes from.
- Propose one big rewrite. Split it into smaller proposals.
- Copy secret values into the report.

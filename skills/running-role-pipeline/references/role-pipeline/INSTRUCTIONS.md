# Role pipeline: instructions and map

Entry point for the six pipeline roles and the context around them. Open it when you are lost or a brief leaves you unsure where something lives. Don't read it on every task. Search before reading (`~/.cursor/rules/context-economy.mdc`).

## Layout (`~/.cursor/agents/`)
```
<role>-subagent.md      short role briefs, the registered agents (six)
shared-contract.md      short contract for every role
verifier.md, context-reviewer.md, skill-evaluator.md   general-purpose subagents
role-pipeline/
  INSTRUCTIONS.md       this file
  references/           checklists and templates, opened by the step that names them
  long-form/            original detailed brief for each role, plus the original contract
```

## Roles
Every role has a short brief (`~/.cursor/agents/<role>-subagent.md`) and a long form (`~/.cursor/agents/role-pipeline/long-form/<role>-subagent.md`) for the same role. Read your own long form only when the brief leaves a decision unclear.

| Role | Reference (relative to this folder) | Hands off to |
|---|---|---|
| product-manager | `references/pm-prd-template.md` | UI/UX if triggered, else engineering |
| ui-ux-developer | `references/uiux-spec-checklist.md` | engineering |
| software-engineer | `references/swe-definition-of-done.md` | security if required, else next active role |
| security-engineer | `references/sec-review-checklist.md` | growth if active, else project lead; BLOCKED returns to engineering |
| growth-marketing | `references/growth-measurement-spec.md` | project lead |
| project-lead | `references/lead-readiness-checklist.md` | the owner only |

All roles also use `references/contract-plan-template.md`, `references/contract-escalation.md` and `references/contract-horizontal-checklist.md`. The `running-role-pipeline` skill sets the tier, the required roles and the skips in the manifest.

## Layers, outermost first
1. **Always-on rules:** `~/.cursor/rules/` (`context-economy.mdc`: what to read, when to checkpoint, when to delegate).
2. **Pipeline skill:** `~/.agents/skills/running-role-pipeline/SKILL.md`.
3. **Role brief**, then its **long form**.
4. **References** in `role-pipeline/references/`.
5. **Enforcement:** hooks, permissions and CI. They override every file above. Never weaken them (`shared-contract.md`, "Never" list).

## Where things live
| Need | Path or name | Typical users |
|---|---|---|
| Resume state | `.agents/STATE.md` (lead writes, others read) | all |
| Active plans and decisions | `docs/plans/` | product manager, lead |
| Workstream artifacts | `docs/workstreams/<task-id>/<role>/` | all |
| Save state before compaction or a long run | `/checkpoint` | all |
| Offload broad searches | `delegating-to-subagents` skill | all |
| Independent check of finished work | `verifier` subagent | engineering before handoff; lead for integrated validation |
| Review of changes to agent context (AGENTS.md, CLAUDE.md, skills, rules, subagents, commands, hooks) | `gating-context-changes` skill and `context-reviewer` subagent | any role whose workstream edits them; security when hooks, permissions or enforcement change; lead before readiness |
| Skill format checks | `~/.agents/skills/validating-skill-format/` | a workstream that adds or changes a skill |
| Skill evals | `~/.agents/skills/evaluating-skills/` and `skill-evaluator` subagent | same |

## Rules of thumb
- A change to a hook, permission or enforcement script is REJECT at review unless the user approved it in writing. The author never reviews their own change.
- A workstream that changes agent context needs a `context-reviewer` verdict, and for skills, eval results. Without them the claim is UNVERIFIED.
- Follow only the links your charter depends on. Don't wander between role files.

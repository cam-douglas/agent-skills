# Context map

How the pieces of this environment connect. Open it when a role brief leaves you unsure where something lives or which control applies. Use only the rows you need, and search before reading (`~/.cursor/rules/context-economy.mdc`).

## Layers, outermost first
1. **Always-on rules:** `~/.cursor/rules/` (`context-economy.mdc`: what to read, when to checkpoint, when to delegate).
2. **Pipeline skill:** `~/.agents/skills/running-role-pipeline/SKILL.md` assigns roles, tiers and the manifest. Its `references/` holds `shared-contract.md`, this map and the contract and role references.
3. **Role brief** (short, this folder) and its **long form** (`~/Users/camdouglas/.cursor/agents/role-pipeline<role>-subagent.md`, same role, more detail and rationale).
4. **Role references:** the checklists beside `shared-contract.md`.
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
- Role briefs link up to their long form and across to this map. Don't hop between role files; follow only links your charter depends on.

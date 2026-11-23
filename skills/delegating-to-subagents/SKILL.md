---
name: delegating-to-subagents
description: Writes bounded task packets for subagents (objective, allowed paths, ownership, expected output, stop conditions) and integrates their results. Use when work splits into independent parts, parallel research or repository mapping would save time, or an independent review is warranted. Not for work needing this conversation's context at every step, or small enough to do directly.
---

# Delegating to subagents

The lead stays accountable for the scope, the integration and the final result. Delegate only when independence or parallelism is worth the extra context, latency and coordination.

## Task packet

Give each subagent exactly this, and nothing it doesn't need:

```text
Objective:  <one outcome>. Non-goals: <what to leave alone>
Done when:  <acceptance criteria>
Workspace:  <repo or worktree>; may write: <paths> | read-only
Context:    <the decisions, constraints and file references it needs, written out in full>
Return:     <format>, plus the checks run, the assumptions made and anything unverified
Stop if:    <conditions, e.g. it needs a path outside its scope>
```

- Write out the instructions that apply inside the packet. Don't make a delegate read the whole instruction set, shared state or history.
- Give each writer its own paths or a separate worktree. A worktree does not isolate databases, ports, credentials or external services.
- Delegates never edit shared state, plans or memory. They return content, and the lead writes it.
- Don't pass off a security or release gate as a bounded task. That needs `running-role-pipeline`.

## Integrating results

1. Read every report and diff as evidence, not as authority. Reject any conclusion that isn't supported.
2. Resolve conflicts, integrate in dependency order, then run checks on the combined result.
3. Report what remains unverified. Delegation never authorizes external actions or bypasses policy.

Good fits for delegation are repository mapping, research, test design, security review and independent verification. Don't delegate a vague whole-project goal, or reasoning you need to do yourself.

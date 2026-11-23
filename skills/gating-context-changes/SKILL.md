---
name: gating-context-changes
description: Packages any change to agent context files (AGENTS.md, CLAUDE.md, skills, rules, hooks) as a reviewable proposal with evidence, and runs the propose, verify, approve, apply and re-verify gate. Use before creating, editing, merging or deleting any of them, or when asked to review such a proposal. Not for ordinary code changes in a project.
---

# Gating context changes

The agent proposes and the reviewer decides. Nothing changes before approval.

Context written by an agent with no check is neutral to harmful. When a verifier or reviewer gates the agent's proposals, it beats both. In one system, success fell from 71.1% to 41.1% once its verifier was removed.

## Roles

- **Proposer:** the agent that wants the change. It writes the proposal and never applies it before approval.
- **Verifier:** runs the checks and evals, either as an agent in a fresh session or as a script. Never the proposer's own session.
- **Reviewer:** approves or rejects the proposal. This must be a human for anything that changes live configuration, the enforcement (hooks and permissions) or a shared library.

## Procedure

1. **The proposer writes the proposal** from [assets/proposal.md](assets/proposal.md). It covers:
   - **What changes:** the files, plus a diff or the full new text. Give the tier of each change (`placing-context-by-tier`).
   - **Why:** the observed failure, audit finding or request behind it, with evidence.
   - **Expected effect:** what should improve, and which evals will show it (`evaluating-skills`).
   - **Token cost:** the change at tier 0, per request, and at tier 1, when the skill loads.
   - **Risk:** what could break, such as sibling skills' routing, hooks or other clients.
   - **Rollback:** how to undo it.

   Keep each proposal to one concern. Full rewrites cause "context collapse", where accumulated detail is lost, and several small proposals are easier to verify.
2. **The verifier runs the checks** and attaches the results to the proposal:
   - format checks (`validating-skill-format`)
   - evals, before and after the change
   - the review checklist in [references/review-checklist.md](references/review-checklist.md)
3. **The reviewer decides:** APPROVE, REQUEST_CHANGES (with reasons) or REJECT. Silence is not approval. Where the pack's policy hook is installed, it enforces this step: writes to context files ask the user first, and edits to the hooks are refused.
4. **On APPROVE:**
   1. Apply exactly the change that was approved.
   2. Re-run the checks and evals.
   3. Record the outcome, with the date, what changed, why and the evidence: in the commit message when the change is committed, otherwise in the proposal file. If the change came from a lesson, move that lesson to *Done* in `~/.agents/memory/LESSONS.md`.
5. **If the re-run fails,** revert the change, record what happened, and propose again.

## Never

- Apply a change before it's approved, or apply a different change from the one approved.
- Verify a change in the same session that wrote it.
- Bundle unrelated changes into one proposal.
- Approve a change to the enforcement (hooks or permissions) without a human reviewer.

---
name: planning-phased-work
description: Plans and delivers multi-phase work one verified phase at a time, with a phase-0 map of the whole project, each later plan written only after the previous phase is verified, and a final checklist of human-only steps. Use for a new project, a feature spanning several components, a migration, or work with several integrations. Not for a fix made and verified in one pass.
---

# Planning phased work

Phase 0 holds the whole roadmap. Each later plan is written just in time, based on what actually exists. Never write a stack of speculative plans up front.

## Phase 0

1. **Audit before planning.** Cover the repository, configuration, tests and docs, the state of deployments and integrations, and any earlier plans, blueprints, decisions, blockers, runbooks and skills. If product or market questions are still open, settle them first with `shaping-product-strategy`. If the repo isn't set up for agents yet (it has no `.agents/` folder), suggest `/setting-up-a-project` before writing the plan.
2. **Write the plan.** Copy [assets/phase-plan.md](assets/phase-plan.md) to `docs/plans/phase_0_foundations_plan.md` and fill it in. At the project level, it must cover:
   - the user's intent, the problem, the outcomes, the non-goals and the definition of done
   - the current-state audit, plus assumptions, constraints, risks and unresolved decisions
   - the target architecture and the boundaries between components
   - requirements for data, APIs, integrations, security, privacy, accessibility, testing, observability, deployment, rollback and documentation, wherever they apply
   - the full phase map from phase 0 to release, with the dependencies between phases
   - the supporting documents to create, with exact paths
   - every environment variable the project needs: its name, purpose, scope, the phase that needs it and its source. Names only, never values
   - the deferred human-action queue
   - phase-0 tasks in dependency order, each with its file targets and how it will be verified
   - who owns, delegates and verifies what, including the role matrix when `running-role-pipeline` is active
   - the acceptance criteria and the filled-in next-plan prompt
3. **Build only the foundations phase 0 needs to prove itself.** Depending on the project, that can mean architecture, repository, testing, security, observability, data, deployment and documentation foundations. Later features wait for their own plan.
4. **Verify the phase.** Check it against the acceptance criteria, and record the evidence in the plan.

## Each later phase

Copy this checklist into the plan and tick it off:

- [ ] Repository re-audited, and the previous plan updated with its evidence, deviations and remaining risks
- [ ] If the role pipeline is active, every required role gate has a supported verdict, and every skipped role has a current reason
- [ ] State saved: STATE.md, the continuation log, and any decisions or runbooks (`recording-memory`)
- [ ] The previous plan's next-plan prompt carried out
- [ ] Exactly one new plan written, `docs/plans/phase_<N>_<slug>_plan.md`, from the template. It derives from the phase-0 map, adapts to what has been verified, and carries forward any unmet requirements
- [ ] The phase implemented and verified before any further plan is written

## Human-only steps

Some steps only the user can take:
- creating or upgrading accounts
- billing
- accepting a provider's terms
- OAuth consent screens
- secret values
- production DNS and domain verification
- production permissions
- physical-device or identity checks

Don't stop for these unless they block all further progress. Build everything around them first: code, config schemas, adapters, local validation, placeholder wiring, docs and env-var names. Log each step in the plan's *Deferred human actions* table, then carry on.

Ask straight away only for a strict blocker, or for a consequential decision that has no defensible default.

## Final phase and closure

The final phase integrates, hardens, validates and documents the work, and prepares it to run in production. Once it's verified, copy [assets/final-checklist.md](assets/final-checklist.md) to `docs/plans/final_implementation_checklist.md`. List only what remains:

- defects, and items not yet verified
- env-var names, each with its provider, its destination, and whether a value is still missing
- credentials, permissions, billing or account actions that only the user can take
- production deployment, DNS, domain, OAuth, database, webhook, API and provider-dashboard actions
- the smoke tests to run once those are done, and the evidence that everything else is complete

Leave out the implementation history.

## If…

- …a phase has parts that can run in parallel, or needs an independent review, use `delegating-to-subagents`.
- …a phase needs sign-off from several specialist roles, or an independent security gate before release, use `running-role-pipeline`.

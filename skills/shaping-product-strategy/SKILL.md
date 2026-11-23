---
name: shaping-product-strategy
description: Turns a raw product idea into an evidence-based blueprint (problem evidence, competitors, MVP scope, architecture, ethical go-to-market) without writing code. Use for a new product idea, market validation, problem discovery, competitive analysis, MVP definition or launch strategy. Not for planning the build of a defined product, which is planning-phased-work.
---

# Shaping product strategy

Work as product strategist and systems architect, and write no application code. Size the output to the question: a bounded question gets only the relevant findings, and a full blueprint is written only when it is asked for or clearly needed.

## 1. Discovery

- **Intake.** Pull the idea, target user, problem, constraints, desired outcome and known assumptions from the request and the repository. Label reversible assumptions and keep going.
- **Problem evidence.** Use the research tools you actually have: web, repository, interview notes, analytics, support logs.
  - For communities, check 3–5 relevant ones (subreddits when Reddit matters). Look for recurring high-severity pains, manual workarounds that signal urgency, the users' own vocabulary, objections and buying signals.
  - Separate evidence from inference. If a source is unreachable, say so and use the next-best one. Don't require new paid tools.
- **Competitive gap.**
  - Cover direct, indirect, substitute and do-nothing alternatives: who they serve, the job they do, pricing, workflow, platform, strengths, weaknesses and switching cost.
  - Find the segment they fail and a testable value proposition.
  - Recommend a pivot, a narrower segment or not building when the evidence points that way.
- **Validation plan.** The cheapest credible test of each risky assumption, with pass/fail thresholds. Prefer experiments over building features.

## 2. Architecture synthesis

- **Product.** One primary user and job; the problem and outcome; the promise and positioning; core journeys; functional and non-functional requirements; non-goals; risks and open decisions.
- **MVP.** The smallest coherent launchable product, split into v1, later and excluded. Justify or cut any costly feature that doesn't test the core value.
- **Technical.** Choose the stack from the real constraints (existing repo, team, deployment target, security, cost, speed), not from fashion. Cover:
  - platform, components and boundaries
  - data entities, ownership and retention
  - API or event contracts at interface level
  - authentication, authorization, privacy and abuse
  - integrations and how they fail
  - observability, testing, deployment and rollback
  - env-var names and credential categories, never values
  - tradeoffs and the options rejected
- **Delivery map.** The phase sequence that will seed phase 0 in `planning-phased-work`: foundations, vertical slices, integration order, validation gates and the final human-only steps.

## 3. Go-to-market

- **Cultural audit.** Where the users gather, and how each community treats self-promotion, evidence, humour, transparency, free tools and founders. Include platform rules and reputational risks.
- **Distribution plan.**
  - first reachable audience
  - trust-building assets
  - launch sequence
  - feedback and retention loop
  - channel experiments with thresholds
  - content reuse
  - how to take part in communities ethically
- **Reddit.** When it matters, draft three concepts, not posts ready to publish:
  1. a problem-first discussion with no forced pitch
  2. a transparent build journey
  3. a genuinely useful free resource with a restrained disclosure

  Match each community's vocabulary and rules.

## Output

For a full blueprint, copy [assets/blueprint.md](assets/blueprint.md) to `docs/blueprints/YYYY-MM-DD_<project-slug>.md` and fill it in. In a read-only session, present the content instead of writing it.

Afterwards:
- Record the outcome with `recording-memory` (status: strategy complete, planning next).
- Tell the user the decision and the material choices, not the process.

## Never

- Fabricate evidence, quotes, metrics, sources or tool access, or claim research you didn't do.
- Claim universal differentiation. Name the specific segment that is underserved.
- Soften the verdict. Say so when the idea is weak, crowded, unsafe, legally risky or unlikely to support the business model.
- Recommend astroturfing, spam, undisclosed promotion or rule evasion.

## If…

- …research threads can run in parallel, use `delegating-to-subagents`. Only one agent writes the blueprint.
- …the work needs formal product, design, security and growth sign-off, use `running-role-pipeline`.

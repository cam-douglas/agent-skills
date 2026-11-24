# SKILLS.md

The registry of every skill in this pack, for choosing the right one: what each does, when to use it and when not to, how to start it, and the files and other skills it works with.

It's generated from each skill's own `SKILL.md` and files by `python3 skills/maintaining-a-skill-library/scripts/skills_catalog.py .`. Never edit it by hand: change the skill, then run that command. `check-all.sh` fails while this file is out of date. Nothing loads it on every request; read it on demand.

## Selection rule

Before improvising a procedure, check whether a skill below covers it. Load the one skill whose "When to use" matches the task. If its "When not to use" names a sibling that fits better, use that one instead.

## Entry format

Each entry gives the skill's scope, purpose, when to use it, when not to, how to start it, any constraints, its bundled files, and the other skills it works with.

## Index

| Skill | Scope | Purpose |
|---|---|---|
| [`auditing-context-files`](#skill-auditing-context-files) | user | Audits a whole set of agent context files (always-on files, rules, skills, hooks) against the tier model and produces measured, ranked change proposals without editing anything. |
| [`auditing-technical-seo`](#skill-auditing-technical-seo) | stack | Traces why a page is missing from Google or not indexed by comparing it with a healthy page, through redirects, robots.txt, noindex, a wrong canonical, sitemaps and the HTML crawlers get without JavaScript. |
| [`building-search-authority`](#skill-building-search-authority) | stack | Scores and builds E-E-A-T with trust as the gate, verifying each claim, author credential and piece of first-hand proof, and keeping the company description consistent on every page from one brand-facts file. |
| [`committing-safely`](#skill-committing-safely) | global | Makes git commits, merges, rebases, tags and pushes under the anonymous agent identity, and keeps secrets out of history. |
| [`creating-a-skill`](#skill-creating-a-skill) | global | Creates a new agent skill end to end, confirming the gap it fills, checking for overlap, scaffolding the folder, drafting it, adding evals, validating it and proposing it for review. |
| [`delegating-to-subagents`](#skill-delegating-to-subagents) | global | Writes bounded task packets for subagents (objective, allowed paths, ownership, expected output, stop conditions) and integrates their results. |
| [`deploying-to-vercel`](#skill-deploying-to-vercel) | stack | Deploys a Next.js app to Vercel through Git integration or the Vercel CLI, links a clone to its project, pulls env vars for local development and debugs failed builds. |
| [`enforcing-rules-in-code`](#skill-enforcing-rules-in-code) | global | Moves rules that must always hold out of prose into hooks, permission rules or CI, and ships the pack's own policy, session and git hooks. |
| [`evaluating-skills`](#skill-evaluating-skills) | global | Designs and runs evals for agent skills and context files (trigger prompts, near misses, with-and-without runs on each model) and records the results. |
| [`gating-context-changes`](#skill-gating-context-changes) | global | Packages any change to agent context files (AGENTS.md, CLAUDE.md, skills, rules, hooks) as a reviewable proposal with evidence, and runs the propose, verify, approve, apply and re-verify gate. |
| [`improving-ai-citations`](#skill-improving-ai-citations) | stack | Fixes what ChatGPT, Perplexity or another AI answer says about a brand, by capturing the answer and its sources, correcting it at its source on or off the site, and earning disclosed mentions on Reddit and YouTube. |
| [`improving-skills-from-failures`](#skill-improving-skills-from-failures) | global | Turns an observed agent failure, a repeated user correction or an eval regression into a small, evidence-backed edit to the skill or context file responsible, rather than a rewrite. |
| [`launch-pipeline`](#skill-launch-pipeline) | user | Runs the complete product delivery lifecycle from one parent agent, covering intake, strategy, phased planning, role gates, remediation and closure. |
| [`linking-context-files`](#skill-linking-context-files) | global | Applies the conventions for how agent context files point to each other, covering conditional pointers, one-hop references, one home per fact, purpose-first openings and tables of contents. |
| [`maintaining-a-skill-library`](#skill-maintaining-a-skill-library) | user | Sets up, restructures and prunes a skill library and reviews the lessons agents filed in LESSONS.md, covering global, stack and project scope, linking one library into every client, routing past about 20 skills, and pruning on usage. |
| [`maintaining-content-freshness`](#skill-maintaining-content-freshness) | stack | Keeps a site's core pages verifiably current, with one date source feeding visible updated dates, JSON-LD and sitemap lastmod, dated change logs, prices and figures rendered from data, IndexNow pings and a stale-page report. |
| [`mapping-search-content`](#skill-mapping-search-content) | stack | Maps the questions a site should answer, including the sub-questions AI Mode and ChatGPT fan out to, onto one best page per intent, with topic clusters, location pages and internal links, then edits titles, headings and meta descriptions. |
| [`measuring-search-visibility`](#skill-measuring-search-visibility) | stack | Measures SEO, AEO and GEO results for a fixed set of URLs, with equal before-and-after windows, raw counts and denominators, and a repeatable AI citation panel. |
| [`migrating-supabase-schema`](#skill-migrating-supabase-schema) | stack | Writes Supabase SQL migrations in the repo and verifies local against remote migration history for a linked hosted project. |
| [`optimising-answer-passages`](#skill-optimising-answer-passages) | stack | Writes and rewrites page copy for answer engines (AEO) so snippets, voice assistants and AI search engines can lift and cite it, with a self-contained lead and 50-word answers that keep their conditions. |
| [`optimising-search-verticals`](#skill-optimising-search-verticals) | stack | Optimises specialist search surfaces by reconciling Google Business Profiles, Merchant Center feeds, hreflang variants, news, image and video pages with what the page shows, through to the intended action. |
| [`optimising-whole-site-search`](#skill-optimising-whole-site-search) | stack | Coordinates a full SEO, AEO and GEO audit and rollout across a whole site, from a URL inventory and baseline to prioritised fixes and a ledger of every page. |
| [`placing-context-by-tier`](#skill-placing-context-by-tier) | global | Decides which tier a piece of agent context belongs in, from always-on files and the skill list down to skill bodies, reference files, scripts and project state, and checks each tier's token budget. |
| [`planning-phased-work`](#skill-planning-phased-work) | global | Plans and delivers multi-phase work one verified phase at a time, with a phase-0 map of the whole project, each later plan written only after the previous phase is verified, and a final checklist of human-only steps. |
| [`recording-memory`](#skill-recording-memory) | global | Reads and writes the agent's working state and memory (.agents/STATE.md, task files, blockers, decision records, runbooks, daily logs) so any session or agent can resume work. |
| [`running-role-pipeline`](#skill-running-role-pipeline) | global | Runs the gated multi-role pipeline (product, UI/UX, engineering, security, growth, project lead) with a manifest, per-role evidence, verdicts and an owner handoff. |
| [`setting-up-a-project`](#skill-setting-up-a-project) | user | Bootstraps a repository for agents with one script, creating the project AGENTS.md and pointer file, .agents state and memory, a docs index, secret ignores and git safety hooks, or migrates a repo that carries a copy of an older agent control plane. |
| [`shaping-product-strategy`](#skill-shaping-product-strategy) | global | Turns a raw product idea into an evidence-based blueprint (problem evidence, competitors, MVP scope, architecture, ethical go-to-market) without writing code. |
| [`validating-search-schema`](#skill-validating-search-schema) | stack | Creates or repairs schema markup and structured data in each page template as one JSON-LD graph per page, with stable entity IDs and only facts readers can see, then validates it. |
| [`validating-skill-format`](#skill-validating-skill-format) | global | Checks a skill folder against the Agent Skills spec and each client's extensions (name and description rules, optional fields, layout, links, size limits, discovery paths). |
| [`vetting-third-party-skills`](#skill-vetting-third-party-skills) | global | Vets a skill, plugin or rules file from outside your library before installing or updating it, by pinning a version, reading every script, checking what it can reach and preferring instruction-only skills. |
| [`writing-agents-md`](#skill-writing-agents-md) | global | Writes or trims always-on agent files (AGENTS.md, CLAUDE.md, GEMINI.md, nested per-directory AGENTS.md) so they hold only commands, hard rules, traps and a skill index. |
| [`writing-skill-descriptions`](#skill-writing-skill-descriptions) | global | Writes and tunes the name and description that decide whether an agent loads a skill, using what, when and not-for sentences that stop sibling skills shadowing each other. |
| [`writing-skill-instructions`](#skill-writing-skill-instructions) | global | Writes the body of a SKILL.md as a short procedure the model couldn't infer, with checks, the mistakes that matter, examples and, where a step must be exact, bundled scripts. |

## Global skills (18)

Every agent's skill list shows these, and the agent loads one when a task matches.

### Skill: committing-safely

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Makes git commits, merges, rebases, tags and pushes under the anonymous agent identity, and keeps secrets out of history.
- **When to use:** Use for any git operation that writes a commit or tag, before staging files that might contain credentials, or when a git hook blocks an action.
- **When not to use:** Not for commit-message style or branching strategy.
- **How to access:** `skills/committing-safely/SKILL.md`
- **Constraints:** Requires git. Repository hooks enforce the same rules where installed.
- **Related files:** none
- **Works with:** `enforcing-rules-in-code`

### Skill: creating-a-skill

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Creates a new agent skill end to end, confirming the gap it fills, checking for overlap, scaffolding the folder, drafting it, adding evals, validating it and proposing it for review.
- **When to use:** Use when asked to write, make or package a skill, or to turn a repeated procedure or correction into one.
- **When not to use:** Not for changing an existing skill, which is improving-skills-from-failures.
- **How to access:** `skills/creating-a-skill/SKILL.md`
- **Related files:** `references/example-skill.md`
- **Works with:** `enforcing-rules-in-code`, `evaluating-skills`, `gating-context-changes`, `improving-skills-from-failures`, `linking-context-files`, `maintaining-a-skill-library`, `validating-skill-format`, `vetting-third-party-skills`, `writing-agents-md`, `writing-skill-descriptions`, `writing-skill-instructions`

### Skill: delegating-to-subagents

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Writes bounded task packets for subagents (objective, allowed paths, ownership, expected output, stop conditions) and integrates their results.
- **When to use:** Use when work splits into independent parts, parallel research or repository mapping would save time, or an independent review is warranted.
- **When not to use:** Not for work needing this conversation's context at every step, or small enough to do directly.
- **How to access:** `skills/delegating-to-subagents/SKILL.md`
- **Related files:** none
- **Works with:** `running-role-pipeline`

### Skill: enforcing-rules-in-code

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Moves rules that must always hold out of prose into hooks, permission rules or CI, and ships the pack's own policy, session and git hooks.
- **When to use:** Use when a written rule keeps being broken, a mistake would be costly or irreversible (secrets, git identity, force pushes, production), a hook blocked something, or a hook needs adding or testing.
- **When not to use:** Not for preferences or one-off corrections.
- **How to access:** `skills/enforcing-rules-in-code/SKILL.md`
- **Related files:** `assets/claude-code.json`, `assets/cursor-hooks.json`, `references/policy-hook.md`, `scripts/config.json`, `scripts/context.mjs`, `scripts/git-guard.mjs`, `scripts/install-git-hooks.sh`, `scripts/policy.mjs`, `scripts/rules.mjs`, `scripts/shared.mjs`
- **Works with:** `gating-context-changes`

### Skill: evaluating-skills

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Designs and runs evals for agent skills and context files (trigger prompts, near misses, with-and-without runs on each model) and records the results.
- **When to use:** Use when testing a new or changed skill or context file, checking routing, or comparing models.
- **When not to use:** Not for fixing a skill after a regression (improving-skills-from-failures) or checking format (validating-skill-format).
- **How to access:** `skills/evaluating-skills/SKILL.md`
- **Related files:** `assets/evals.template.json`, `assets/results.template.md`, `references/routing-baseline.md`, `scripts/route_eval.py`
- **Works with:** `improving-skills-from-failures`, `validating-skill-format`

### Skill: gating-context-changes

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Packages any change to agent context files (AGENTS.md, CLAUDE.md, skills, rules, hooks) as a reviewable proposal with evidence, and runs the propose, verify, approve, apply and re-verify gate.
- **When to use:** Use before creating, editing, merging or deleting any of them, or when asked to review such a proposal.
- **When not to use:** Not for ordinary code changes in a project.
- **How to access:** `skills/gating-context-changes/SKILL.md`
- **Related files:** `assets/proposal.md`, `references/review-checklist.md`
- **Works with:** `evaluating-skills`, `placing-context-by-tier`, `validating-skill-format`

### Skill: improving-skills-from-failures

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Turns an observed agent failure, a repeated user correction or an eval regression into a small, evidence-backed edit to the skill or context file responsible, rather than a rewrite.
- **When to use:** Use when a skill misfired or was ignored, the user repeats a correction that should stick, or evals regressed.
- **When not to use:** Not for creating a skill from scratch, which is creating-a-skill.
- **How to access:** `skills/improving-skills-from-failures/SKILL.md`
- **Related files:** `assets/failure-report.md`
- **Works with:** `creating-a-skill`, `enforcing-rules-in-code`, `gating-context-changes`, `maintaining-a-skill-library`, `writing-agents-md`, `writing-skill-descriptions`, `writing-skill-instructions`

### Skill: linking-context-files

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Applies the conventions for how agent context files point to each other, covering conditional pointers, one-hop references, one home per fact, purpose-first openings and tables of contents.
- **When to use:** Use when splitting a long file, adding references, or fixing duplicated or drifting facts.
- **When not to use:** Not for a skill's content (writing-skill-instructions) or doc indexes in AGENTS.md (writing-agents-md).
- **How to access:** `skills/linking-context-files/SKILL.md`
- **Related files:** none
- **Works with:** `committing-safely`, `gating-context-changes`, `planning-phased-work`, `validating-skill-format`, `writing-agents-md`, `writing-skill-instructions`

### Skill: placing-context-by-tier

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Decides which tier a piece of agent context belongs in, from always-on files and the skill list down to skill bodies, reference files, scripts and project state, and checks each tier's token budget.
- **When to use:** Use when deciding where a rule, fact or procedure should live, or when estimating per-request context cost.
- **When not to use:** Not for writing an AGENTS.md itself, which is writing-agents-md.
- **How to access:** `skills/placing-context-by-tier/SKILL.md`
- **Related files:** `references/evidence.md`
- **Works with:** `enforcing-rules-in-code`, `linking-context-files`, `writing-agents-md`

### Skill: planning-phased-work

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Plans and delivers multi-phase work one verified phase at a time, with a phase-0 map of the whole project, each later plan written only after the previous phase is verified, and a final checklist of human-only steps.
- **When to use:** Use for a new project, a feature spanning several components, a migration, or work with several integrations.
- **When not to use:** Not for a fix made and verified in one pass.
- **How to access:** `skills/planning-phased-work/SKILL.md`
- **Related files:** `assets/final-checklist.md`, `assets/phase-plan.md`
- **Works with:** `delegating-to-subagents`, `recording-memory`, `running-role-pipeline`, `setting-up-a-project`, `shaping-product-strategy`

### Skill: recording-memory

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Reads and writes the agent's working state and memory (.agents/STATE.md, task files, blockers, decision records, runbooks, daily logs) so any session or agent can resume work.
- **When to use:** Use when starting or resuming multi-step work, after a phase, risky change or failed attempt, when a decision should be recorded or a procedure kept, or before compaction.
- **When not to use:** Not for read-only answers.
- **How to access:** `skills/recording-memory/SKILL.md`
- **Related files:** `assets/LESSONS.md`, `assets/MEMORY.md`, `assets/STATE.md`, `assets/blocker.md`, `assets/decision.md`, `assets/runbook.md`, `scripts/init-memory.sh`
- **Works with:** `creating-a-skill`, `gating-context-changes`

### Skill: running-role-pipeline

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Runs the gated multi-role pipeline (product, UI/UX, engineering, security, growth, project lead) with a manifest, per-role evidence, verdicts and an owner handoff.
- **When to use:** Use when the user asks for role or owner sign-off, several specialists must hand work on, or a security-, money-, data- or production-sensitive change needs an independent security gate.
- **When not to use:** Not for ordinary features or bounded fixes.
- **How to access:** `skills/running-role-pipeline/SKILL.md`
- **Related files:** `assets/charter.md`, `assets/evidence.md`, `assets/handoff.md`, `assets/manifest.md`, `assets/owner-handoff.md`, `assets/plan.md`, `references/growth-marketing-subagent.md`, `references/product-manager-subagent.md`, `references/project-lead-subagent.md`, `references/security-engineer-subagent.md`, `references/shared-contract.md`, `references/software-engineer-subagent.md`, `references/ui-ux-developer-subagent.md`
- **Works with:** `delegating-to-subagents`, `recording-memory`

### Skill: shaping-product-strategy

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Turns a raw product idea into an evidence-based blueprint (problem evidence, competitors, MVP scope, architecture, ethical go-to-market) without writing code.
- **When to use:** Use for a new product idea, market validation, problem discovery, competitive analysis, MVP definition or launch strategy.
- **When not to use:** Not for planning the build of a defined product, which is planning-phased-work.
- **How to access:** `skills/shaping-product-strategy/SKILL.md`
- **Related files:** `assets/blueprint.md`
- **Works with:** `delegating-to-subagents`, `planning-phased-work`, `recording-memory`, `running-role-pipeline`

### Skill: validating-skill-format

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Checks a skill folder against the Agent Skills spec and each client's extensions (name and description rules, optional fields, layout, links, size limits, discovery paths).
- **When to use:** Use when validating a SKILL.md, fixing a validator error, porting a skill to another agent, or when a client doesn't list a skill.
- **When not to use:** Not for judging content quality, which is writing-skill-instructions.
- **How to access:** `skills/validating-skill-format/SKILL.md`
- **Constraints:** The checker needs Python 3.8 or later. skills-ref is optional.
- **Related files:** `references/clients.md`, `scripts/check-all.sh`, `scripts/check_skills.py`
- **Works with:** `maintaining-a-skill-library`, `writing-skill-instructions`

### Skill: vetting-third-party-skills

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Vets a skill, plugin or rules file from outside your library before installing or updating it, by pinning a version, reading every script, checking what it can reach and preferring instruction-only skills.
- **When to use:** Use when asked to install or copy a skill from a marketplace, GitHub, a plugin or a teammate.
- **When not to use:** Not for reviewing your own skills, which is gating-context-changes.
- **How to access:** `skills/vetting-third-party-skills/SKILL.md`
- **Related files:** none
- **Works with:** `evaluating-skills`, `gating-context-changes`, `writing-skill-descriptions`

### Skill: writing-agents-md

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Writes or trims always-on agent files (AGENTS.md, CLAUDE.md, GEMINI.md, nested per-directory AGENTS.md) so they hold only commands, hard rules, traps and a skill index.
- **When to use:** Use when creating, editing or shortening one, adding monorepo package rules, or making agents use a large set of local docs.
- **When not to use:** Not for SKILL.md files, which is writing-skill-instructions.
- **How to access:** `skills/writing-agents-md/SKILL.md`
- **Related files:** none
- **Works with:** `creating-a-skill`, `enforcing-rules-in-code`, `gating-context-changes`, `maintaining-a-skill-library`, `setting-up-a-project`, `validating-skill-format`, `writing-skill-instructions`

### Skill: writing-skill-descriptions

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Writes and tunes the name and description that decide whether an agent loads a skill, using what, when and not-for sentences that stop sibling skills shadowing each other.
- **When to use:** Use when writing a description, when a skill triggers on the wrong tasks or never, or when two skills look alike.
- **When not to use:** Not for the instructions inside a skill, which is writing-skill-instructions.
- **How to access:** `skills/writing-skill-descriptions/SKILL.md`
- **Related files:** none
- **Works with:** `committing-safely`, `evaluating-skills`, `validating-skill-format`, `writing-skill-instructions`

### Skill: writing-skill-instructions

- **Scope:** Global: in every agent's skill list, and loaded when a task matches.
- **Purpose:** Writes the body of a SKILL.md as a short procedure the model couldn't infer, with checks, the mistakes that matter, examples and, where a step must be exact, bundled scripts.
- **When to use:** Use when drafting or shortening a skill's instructions or adding examples or scripts.
- **When not to use:** Not for the name or description (writing-skill-descriptions) or adding reference files (linking-context-files).
- **How to access:** `skills/writing-skill-instructions/SKILL.md`
- **Related files:** `references/scripts.md`
- **Works with:** `linking-context-files`, `recording-memory`, `writing-skill-descriptions`

## Stack skills (12)

`/setting-up-a-project` links these only into the repos whose files match them, so other projects don't pay for their descriptions.

### Skill: auditing-technical-seo

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Traces why a page is missing from Google or not indexed by comparing it with a healthy page, through redirects, robots.txt, noindex, a wrong canonical, sitemaps and the HTML crawlers get without JavaScript.
- **When to use:** Use for indexing problems, domain moves and redirects, slow templates, single-page apps or blocked AI crawlers.
- **When not to use:** Not for page content (mapping-search-content).
- **How to access:** `skills/auditing-technical-seo/SKILL.md`
- **Constraints:** scripts/check_page.py needs Python 3.8+ (standard library only) and network access to the pages it checks.
- **Related files:** `references/server-rendering.md`, `references/technical-baseline.md`, `scripts/check_page.py`
- **Works with:** `mapping-search-content`

### Skill: building-search-authority

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Scores and builds E-E-A-T with trust as the gate, verifying each claim, author credential and piece of first-hand proof, and keeping the company description consistent on every page from one brand-facts file.
- **When to use:** Use for an E-E-A-T score, author bios, fact-checked bylines, trust pages, case studies or making Google trust a site.
- **When not to use:** Not for off-site mentions (improving-ai-citations).
- **How to access:** `skills/building-search-authority/SKILL.md`
- **Related files:** `assets/brand-facts.json`, `assets/eeat-scorecard.md`, `assets/insight-register.md`, `assets/trust-page-templates.md`, `references/eeat-scoring.md`
- **Works with:** `auditing-technical-seo`, `improving-ai-citations`, `maintaining-content-freshness`, `optimising-answer-passages`, `validating-search-schema`

### Skill: deploying-to-vercel

- **Scope:** Stack: linked into repos that contain any of `vercel.json`, `.vercel`, `package.json:@vercel/`.
- **Purpose:** Deploys a Next.js app to Vercel through Git integration or the Vercel CLI, links a clone to its project, pulls env vars for local development and debugs failed builds.
- **When to use:** Use when a Vercel project is in scope, for preview or production deploys, vercel link or env pull, or when production differs from local.
- **When not to use:** Not for apps hosted elsewhere.
- **How to access:** `skills/deploying-to-vercel/SKILL.md`
- **Related files:** none
- **Works with:** `committing-safely`

### Skill: improving-ai-citations

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Fixes what ChatGPT, Perplexity or another AI answer says about a brand, by capturing the answer and its sources, correcting it at its source on or off the site, and earning disclosed mentions on Reddit and YouTube.
- **When to use:** Use when an AI answer is wrong and you want to fix it, ignores the site or cites a competitor, or for digital PR.
- **When not to use:** Not for citation rates (measuring-search-visibility).
- **How to access:** `skills/improving-ai-citations/SKILL.md`
- **Related files:** `assets/citation-plan.md`, `assets/outreach-templates.md`, `references/platform-playbooks.md`
- **Works with:** `auditing-technical-seo`, `building-search-authority`, `mapping-search-content`, `measuring-search-visibility`, `optimising-answer-passages`

### Skill: maintaining-content-freshness

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Keeps a site's core pages verifiably current, with one date source feeding visible updated dates, JSON-LD and sitemap lastmod, dated change logs, prices and figures rendered from data, IndexNow pings and a stale-page report.
- **When to use:** Use when a page goes out of date, or when adding last-updated dates or fixing sitemap dates.
- **When not to use:** Not for rewriting copy (optimising-answer-passages).
- **How to access:** `skills/maintaining-content-freshness/SKILL.md`
- **Related files:** `assets/freshness-plan.md`, `references/freshness-recipes.md`
- **Works with:** `auditing-technical-seo`, `optimising-answer-passages`

### Skill: mapping-search-content

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Maps the questions a site should answer, including the sub-questions AI Mode and ChatGPT fan out to, onto one best page per intent, with topic clusters, location pages and internal links, then edits titles, headings and meta descriptions.
- **When to use:** Use for a content plan, keyword clusters, content gaps, or pages that compete for one query.
- **When not to use:** Not for writing a page (optimising-answer-passages).
- **How to access:** `skills/mapping-search-content/SKILL.md`
- **Related files:** `assets/topic-map.md`, `references/fan-out-patterns.md`
- **Works with:** `auditing-technical-seo`, `building-search-authority`, `optimising-answer-passages`, `optimising-whole-site-search`, `validating-search-schema`

### Skill: measuring-search-visibility

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Measures SEO, AEO and GEO results for a fixed set of URLs, with equal before-and-after windows, raw counts and denominators, and a repeatable AI citation panel.
- **When to use:** Use for a baseline before a relaunch, a report on organic clicks or search traffic, the share of AI answers linking to the site, or evaluating a release.
- **When not to use:** Not for fixing a wrong AI answer (improving-ai-citations).
- **How to access:** `skills/measuring-search-visibility/SKILL.md`
- **Related files:** `assets/visibility-report.md`
- **Works with:** `improving-ai-citations`, `mapping-search-content`

### Skill: migrating-supabase-schema

- **Scope:** Stack: linked into repos that contain any of `supabase/config.toml`, `supabase/migrations`, `package.json:@supabase/`.
- **Purpose:** Writes Supabase SQL migrations in the repo and verifies local against remote migration history for a linked hosted project.
- **When to use:** Use when tables, RLS policies, functions or indexes must change on a Supabase project, or when migration history looks out of sync.
- **When not to use:** Not for local-only SQL experiments or Postgres hosted elsewhere.
- **How to access:** `skills/migrating-supabase-schema/SKILL.md`
- **Related files:** `references/macos-cli.md`

### Skill: optimising-answer-passages

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Writes and rewrites page copy for answer engines (AEO) so snippets, voice assistants and AI search engines can lift and cite it, with a self-contained lead and 50-word answers that keep their conditions.
- **When to use:** Use to write or draft a page, blog post or FAQ that answers customers' questions or should rank, or to fix a cluttered page without losing SEO content.
- **When not to use:** Not for markup (validating-search-schema).
- **How to access:** `skills/optimising-answer-passages/SKILL.md`
- **Related files:** `assets/content-brief.md`, `assets/example-nexus-labs.html`, `assets/three-tier-template.html`, `references/writing-patterns.md`
- **Works with:** `auditing-technical-seo`, `building-search-authority`, `maintaining-content-freshness`, `mapping-search-content`, `validating-search-schema`

### Skill: optimising-search-verticals

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Optimises specialist search surfaces by reconciling Google Business Profiles, Merchant Center feeds, hreflang variants, news, image and video pages with what the page shows, through to the intended action.
- **When to use:** Use for local search and Maps, shopping feeds, multilingual sites, or news, image or video results.
- **When not to use:** Not for general structured data (validating-search-schema).
- **How to access:** `skills/optimising-search-verticals/SKILL.md`
- **Related files:** `references/vertical-checks.md`
- **Works with:** `validating-search-schema`

### Skill: optimising-whole-site-search

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Coordinates a full SEO, AEO and GEO audit and rollout across a whole site, from a URL inventory and baseline to prioritised fixes and a ledger of every page.
- **When to use:** Use to improve or audit SEO and decide what to fix first, or for a relaunch or multi-template project.
- **When not to use:** Not for one failing page (auditing-technical-seo).
- **How to access:** `skills/optimising-whole-site-search/SKILL.md`
- **Related files:** `assets/site-plan.md`, `references/search-landscape.md`
- **Works with:** `auditing-technical-seo`, `building-search-authority`, `improving-ai-citations`, `maintaining-content-freshness`, `mapping-search-content`, `measuring-search-visibility`, `optimising-answer-passages`, `optimising-search-verticals`, `validating-search-schema`

### Skill: validating-search-schema

- **Scope:** Stack: linked into repos that contain any of `next.config.js`, `next.config.mjs`, `next.config.ts`, `astro.config.mjs`, and 29 more.
- **Purpose:** Creates or repairs schema markup and structured data in each page template as one JSON-LD graph per page, with stable entity IDs and only facts readers can see, then validates it.
- **When to use:** Use for article, product, FAQPage or organisation schema, conflicting plugin output, or pages not eligible for rich results.
- **When not to use:** Not for page copy (optimising-answer-passages).
- **How to access:** `skills/validating-search-schema/SKILL.md`
- **Related files:** `references/structured-data.md`
- **Works with:** `auditing-technical-seo`, `building-search-authority`, `maintaining-content-freshness`, `optimising-answer-passages`

## User-started skills (4)

Hidden from the model's skill list. Only the user starts them, by typing `/<name>`.

### Skill: auditing-context-files

- **Scope:** User-started: type `/auditing-context-files`. It's hidden from the model's skill list.
- **Purpose:** Audits a whole set of agent context files (always-on files, rules, skills, hooks) against the tier model and produces measured, ranked change proposals without editing anything.
- **When to use:** Only when the user asks for an audit or a full review of their agent instructions.
- **When not to use:** Not for editing one known file, which is writing-agents-md or writing-skill-instructions.
- **How to access:** `skills/auditing-context-files/SKILL.md`, or type `/auditing-context-files`
- **Related files:** `assets/audit-report.md`, `references/findings.md`
- **Works with:** `gating-context-changes`, `writing-agents-md`, `writing-skill-instructions`

### Skill: launch-pipeline

- **Scope:** User-started: type `/launch-pipeline`. It's hidden from the model's skill list.
- **Purpose:** Runs the complete product delivery lifecycle from one parent agent, covering intake, strategy, phased planning, role gates, remediation and closure.
- **When to use:** Only when the user invokes /launch-pipeline or explicitly asks for this named lifecycle. Natural requests to plan, strategize, build or resume use the matching skill instead.
- **When not to use:** —
- **How to access:** `skills/launch-pipeline/SKILL.md`, or type `/launch-pipeline`
- **Related files:** none
- **Works with:** `planning-phased-work`, `recording-memory`, `running-role-pipeline`, `setting-up-a-project`, `shaping-product-strategy`

### Skill: maintaining-a-skill-library

- **Scope:** User-started: type `/maintaining-a-skill-library`. It's hidden from the model's skill list.
- **Purpose:** Sets up, restructures and prunes a skill library and reviews the lessons agents filed in LESSONS.md, covering global, stack and project scope, linking one library into every client, routing past about 20 skills, and pruning on usage.
- **When to use:** Only when the user asks to set up, restructure, prune or review their library or its lessons.
- **When not to use:** Not for one skill's content, which is writing-skill-instructions.
- **How to access:** `skills/maintaining-a-skill-library/SKILL.md`, or type `/maintaining-a-skill-library`
- **Related files:** `scripts/install.py`, `scripts/skills_catalog.py`
- **Works with:** `gating-context-changes`, `improving-skills-from-failures`, `setting-up-a-project`, `validating-skill-format`, `writing-agents-md`, `writing-skill-instructions`

### Skill: setting-up-a-project

- **Scope:** User-started: type `/setting-up-a-project`. It's hidden from the model's skill list.
- **Purpose:** Bootstraps a repository for agents with one script, creating the project AGENTS.md and pointer file, .agents state and memory, a docs index, secret ignores and git safety hooks, or migrates a repo that carries a copy of an older agent control plane.
- **When to use:** Only when the user asks to set up, onboard or migrate a repo for agents.
- **When not to use:** Not for editing one AGENTS.md, which is writing-agents-md.
- **How to access:** `skills/setting-up-a-project/SKILL.md`, or type `/setting-up-a-project`
- **Related files:** `assets/cursor-sandbox.json`, `assets/cursorignore`, `assets/docs-readme.md`, `assets/project-agents.md`, `references/legacy-control-plane.md`, `references/owner-controls.md`, `scripts/bootstrap.sh`, `scripts/find-local-changes.py`
- **Works with:** `enforcing-rules-in-code`, `gating-context-changes`, `recording-memory`, `validating-skill-format`, `writing-agents-md`

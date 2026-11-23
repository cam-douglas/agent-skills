---
name: auditing-site-seo
description: Audits a whole website for search and AI-answer visibility (SEO, GEO, AEO, AI Overviews), covering pages not indexed, content crawlers can't read without JavaScript, crawler access, links, dates and structured data, then writes a prioritised fix plan and re-checks it. Use when asked to improve or audit a site's SEO, or why AI answers miss it. Not for one page's copy (writing-answer-first-content).
compatibility: scripts/check_page.py needs Python 3.8+ (standard library only) and network access to the pages it checks.
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Auditing site SEO

Audit the whole site before editing any page. One blocker outweighs every copy fix: a stray `noindex`, content that only appears after JavaScript runs, or a blocked crawler. The audit's output is a prioritised plan with evidence, fixes routed to the sibling skills, and a re-check.

It looks through four lenses:
- **SEO:** ranking for queries
- **GEO:** being cited and summarised by AI answer engines
- **AEO:** being the extracted direct answer, including by voice assistants
- **E-E-A-T:** being trusted

It scores ten capabilities that decide whether AI systems retrieve, trust and cite a site. [references/search-landscape.md](references/search-landscape.md) defines the lenses and the capabilities, and how AI answers pick their sources. Read it when you explain findings or set priorities.

## Procedure

1. **Start the plan.** Copy [assets/audit-plan.md](assets/audit-plan.md) to `docs/seo/audit-YYYY-MM-DD.md`, then fill in its project map:
   - the framework, and how each route renders (static, server or client)
   - the page templates, and where their content comes from (files, a CMS or a database)
   - existing SEO code: head and meta helpers, sitemap and robots generators, JSON-LD, analytics
   - the production URL, and the command that serves a production build locally
   - the entity behind the site (organisation, offerings, people, locations), its audiences, and any YMYL topics
2. **Run the checker** against production or a local production build, never against the dev server:
   ```bash
   python3 scripts/check_page.py <url-or-html-file> [more ...]        # one URL per template
   python3 scripts/check_page.py --robots <site-root-url>
   python3 scripts/check_page.py --sitemap <sitemap-url> <one URL per template>
   ```
   It fetches raw HTML without running JavaScript, as many AI crawlers do. For each page it reports:
   - status, indexing and snippet directives, and the canonical
   - title, description and headings, and whether a full paragraph opens the main content within its first 100 words
   - answer lengths, answers that open with a pronoun, `<details>` blocks, and tables without header cells or with merged cells
   - internal links in the main content, and generic anchor text
   - JSON-LD problems: parse errors, duplicate or dangling `@id`s, properties on the wrong type, facts not shown on the page, and dates that are invalid, in the future or not shown

   `--robots` reports which search and AI crawlers robots.txt lets in. `--sitemap` reports missing, future and build-time `lastmod` values and stale URLs, and compares each page's `dateModified` with its `lastmod`. Once a brand-facts file exists, add `--facts <path>` to compare each page with it. Exit code 1 means a blocker.
3. **Work through the baseline** in [references/technical-baseline.md](references/technical-baseline.md): indexing, rendering, crawler access, snippet controls, on-page basics, speed and site structure. If any route's content, Tier 2 text or JSON-LD exists only after JavaScript runs, fix that first with [references/server-rendering.md](references/server-rendering.md). Record each failure in the plan with its evidence.
4. **Inventory the pages.** In the plan, give each template or key URL one row: its primary query and intent, page type, tiers present, structured data, author and reviewer, first-party evidence, and last real update. Flag:
   - two URLs competing for one intent
   - pages with no internal links pointing to them
   - thin pages, and pages that say nothing competitors don't
   - questions the audience asks that no page answers
5. **Fill in the scorecard** in the plan, from evidence only: the ten capabilities plus the technical basics.
6. **Write the backlog** in this order: blockers, then high-impact items, then improvements. Each item names the page or template, the evidence, the fix, the skill that owns it, and how to check it.
7. **Fix the backlog in that order,** routing each item:

   | Item | Owner |
   |---|---|
   | Indexing, rendering, robots.txt, redirects, speed | This skill |
   | The topic map: fan-out questions, clusters, glossary, location pages, internal links | `mapping-topic-clusters` |
   | Leads, answers, fit statements, tables and lists, first-party insight in the copy | `writing-answer-first-content` |
   | Visible summary, `<details>` depth, JSON-LD | `building-three-tier-pages` |
   | Brand facts, offerings and audiences, authors and credentials, local identifiers, the insight register, trust pages | `establishing-eeat-signals` |
   | Visible dates, change logs, sitemap `lastmod`, IndexNow, stale pages | `maintaining-content-freshness` |
   | Off-site profiles, Reddit, YouTube, publications, reviews, AI citation tracking | `earning-brand-mentions` |

8. **Re-check** every changed template with `check_page.py`. Then put one URL per template through Google's Rich Results Test and the Schema Markup Validator, either with a browser tool or by asking the owner. Log the before and after in the plan.
9. **Hand over the owner's steps** at the end of the plan:
   - verifying Search Console and Bing Webmaster Tools, and submitting the sitemap
   - the Google Business Profile and review platforms
   - the CDN or firewall's bot settings
   - analytics access
   - running the AI citation panel each month

   Also fill in the plan's measurement baseline, including the first run of the AI citation panel.

## Checks
- `check_page.py` exits 0 for every template's URL, and for `--robots` and `--sitemap`.
- Every backlog item has evidence and a check. Every blocker is either fixed or handed to the owner.
- The plan's measurement section has a dated baseline for the queries and questions to track.

## Never
- Edit copy while a blocker stands.
- Audit the dev server or a client-rendered preview. Crawlers see the production HTML.
- Allow or block AI crawlers without the owner's decision. Being cited and being trained on are separate choices, made through separate crawlers.
- Promise rankings or AI citations. Report what changed and what was measured.
- Use tactics Google's spam policies ban: hidden or bot-only text, link schemes, doorway pages, or mass-produced pages for keyword variants.

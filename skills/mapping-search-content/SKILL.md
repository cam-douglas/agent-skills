---
name: mapping-search-content
description: Maps the questions a site should answer, including the sub-questions AI Mode and ChatGPT fan out to, onto one best page per intent, with topic clusters, location pages and internal links, then edits titles, headings and meta descriptions. Use for a content plan, keyword clusters, content gaps, or pages that compete for one query. Not for writing a page (optimising-answer-passages).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Mapping search content

Decide which URL answers each intent, then make each page say so. Group real queries by the task behind them, give each distinct intent one best landing page, and plan the links, so the site reads as a dense web of topical authority rather than scattered pages. AI search splits each question into many sub-queries (query fan-out) and follows a conversation into its next turns. Pages that answer those sub-queries, and link to each other, are retrieved for more of them. The output is `docs/seo/topic-map.md`, which every page brief starts from.

## Procedure

1. **Gather the real queries.**
   - Search Console queries, site-search terms, support tickets, sales-call notes and reviews
   - the brand facts' offerings, audiences and locations (`building-search-authority`)
   - the site plan's URL inventory, if there is one (`optimising-whole-site-search`)

   Copy [assets/topic-map.md](assets/topic-map.md) to `docs/seo/topic-map.md`.
2. **Group them by task,** meaning the job behind the words, not the shared keywords. For each group, check the live results (when the session has web search), including the local results, and the site's existing pages. Label any intent you haven't observed as provisional. Never invent search volumes.
3. **Fan out each core topic** by intent, using [references/fan-out-patterns.md](references/fan-out-patterns.md):
   - definition, and how it works
   - comparison: against the alternatives, "best for", "vs"
   - transactional: price, availability, how to buy or book, "near me"
   - problems and troubleshooting
   - follow-ups: what people ask next in a conversation

   Mark each question as observed, with its source, or predicted.
4. **Give each distinct intent one best landing page.**
   - Keep pages that serve different intents, even when they look alike.
   - Refresh a weak page rather than adding another.
   - Create a page only for a gap the evidence shows.
   - Merge pages that compete for one intent: keep the useful content and links on the surviving page, and 301 the other URL to it.
   - Publish a location page or a keyword variant only where it adds distinct value, such as a real address, team or local facts. Never a template with the town's name swapped in.
5. **Design the clusters:** a pillar page for each core topic, a cluster page for each sub-intent, and a glossary with one entry per industry term.
6. **Edit each page's fields** in the site's own voice: the title, H1, meta description and headings for its intent. Say who the offer suits, why, its trade-offs, and the next step. The answer copy itself belongs to `optimising-answer-passages`.
7. **Plan the links.**
   - The pillar links to every cluster page. Each cluster page links back to it and to two or more siblings.
   - Each glossary term is linked on its first use. Location pages link to the services offered there, and those link back.
   - Anchor text names the target page's entity, never "click here".
   - The breadcrumb follows the cluster hierarchy, and every page is within three clicks of the home page.
8. **List each page's entities** for the JSON-LD: its `about` entity and its `mentions`, each with a Wikidata or Wikipedia URL where one exists (`validating-search-schema`).
9. **Apply or deliver.** Apply the authorised edits, or deliver ready-to-paste copy. For each query group, return the group, the URL, the decision (keep, refresh, create, merge or redirect) and the exact fields changed. On the built page, check the rendered headings, the links, and the path through to the next step.
10. **Re-map** when an offering, audience or location changes, and at least every six months.

## Checks
- Every core offering has a pillar page, and every fan-out intent is assigned to exactly one page. No two pages share a primary query.
- Every page links to its pillar and to two or more siblings, and they link back. No page is an orphan.
- Every location page has facts that appear on no other location page.
- `check_page.py` (`auditing-technical-seo`) reports no internal-link or anchor-text warnings on the changed pages.

## Never
- Create doorway pages: near-identical pages for towns or keyword variants. That's scaled content abuse.
- Invent search volumes, rankings or questions, or present predicted questions as observed.
- Split one intent across several pages, or let several pages compete for one query.
- Remove a page without redirecting its URL and keeping its useful content.
- Publish a glossary entry or a location page that adds nothing to its template.

---
name: mapping-topic-clusters
description: Maps the questions a site should answer and where, with pillar and cluster pages, query fan-out by intent (how it works, comparisons, transactional, follow-ups), a glossary of industry terms, real location pages and internal links. Use for a content plan, keyword research, content gaps, internal linking or deciding what to publish. Not for writing a page (writing-answer-first-content).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Mapping topic clusters

Plan which pages the site needs, which questions each one answers, and how they link, so the site reads as a dense web of topical authority rather than scattered pages. AI search splits each question into many sub-queries (query fan-out) and follows a conversation into its next turns. A site whose pages answer those sub-queries, and link them together, is retrieved for more of them. The output is `docs/seo/topic-map.md`, which every page brief starts from.

## Procedure

1. **Gather the inputs.**
   - the brand facts: the entity, its offerings, audiences and locations (`establishing-eeat-signals`)
   - the audit's page inventory and gaps, if there is one (`auditing-site-seo`)
   - Search Console queries, site-search terms, support tickets, sales-call notes and reviews

   Copy [assets/topic-map.md](assets/topic-map.md) to `docs/seo/topic-map.md`.
2. **List the entities the site should own.** For each core offering, list:
   - the problems it solves, and the jobs people hire it for
   - the operational concepts behind it: methods, components, processes, standards
   - the industry terms a buyer meets
   - the places it serves, where it really serves them
   - the alternatives people compare it with
   - the audiences, as the brand facts define them
3. **Fan out each core topic.** Write the sub-questions an AI search would split it into, by intent, using [references/fan-out-patterns.md](references/fan-out-patterns.md):
   - definition, and how it works
   - comparison: against the alternatives, "best for", "vs"
   - transactional: price, availability, how to buy or book, "near me"
   - problems and troubleshooting
   - follow-ups: what people ask next in a conversation

   Phrase each one the way people ask it. Check the real phrasing in People Also Ask, autocomplete and related searches (when the session has web search), in Search Console, and in the follow-up questions assistants suggest. Mark each question as observed, with its source, or predicted. Never invent search volumes.
4. **Design the clusters.**
   - **One pillar page per core topic:** a comprehensive guide that answers the definition and how-it-works questions, and links to every cluster page.
   - **One cluster page per sub-topic with its own intent:** a comparison, a use case, a problem, the pricing.
   - **A glossary,** with one entry per industry term: a one-sentence definition, linked from every page where the term first appears.
   - **Location pages only where the business really operates,** each with facts unique to that place: its address, team, local projects and local conditions. Never a template with the town's name swapped in.
5. **Assign every question to exactly one page.** Merge questions that share an answer. Where two existing URLs compete for one intent, mark one to merge or redirect. Give each page one primary query.
6. **Plan the links.**
   - The pillar links to every cluster page. Each cluster page links back to it and to two or more siblings.
   - Each glossary term is linked on its first use. Location pages link to the services offered there, and those link back.
   - Anchor text names the target page's entity, never "click here".
   - The breadcrumb follows the cluster hierarchy, and every page is within three clicks of the home page.
7. **Map each page's entities** for the JSON-LD: its `about` entity and its `mentions`, each with a Wikidata or Wikipedia URL where one exists (`building-three-tier-pages`).
8. **Prioritise.** Order the pages to write or fix by business value and by gap, with questions no page answers first. Record a publishing pace the owner can keep. Hand each page to `writing-answer-first-content` as its row of the map.
9. **Re-map** when an offering, audience or location changes, and at least every six months, from fresh Search Console queries and the AI citation panel (`auditing-site-seo`).

## Checks
- Every core offering has a pillar page, and every fan-out intent of each core topic is assigned to a page.
- No two pages share a primary query, and no question is assigned twice.
- Every planned page links to its pillar and to two or more siblings, and they link back. No page is an orphan.
- Every location page has facts that appear on no other location page.
- Once pages ship, `check_page.py` reports no internal-link or anchor-text warnings on them.

## Never
- Create doorway pages: near-identical pages for towns or keyword variants. That's scaled content abuse.
- Invent search volumes, rankings or questions and present them as observed. Label predictions as predictions.
- Split one intent across several pages, or let several pages compete for one query.
- Publish a glossary entry or a location page that adds nothing to its template.

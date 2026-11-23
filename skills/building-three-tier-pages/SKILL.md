---
name: building-three-tier-pages
description: Implements the three-tier architecture in a site's page templates (a scannable visible summary, depth in server-rendered details accordions, and a schema.org JSON-LD graph that mirrors the content). Use when adding structured data or schema markup, building SEO templates, or fixing a cluttered page that must keep its SEO content. Not for the wording (writing-answer-first-content).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Building three-tier pages

Give people a short page and machines the full context, without hiding anything from either. All three tiers are in the HTML the server sends, and Tier 3 never states a fact the page doesn't show.

| Tier | Read by | Holds | Built with |
|---|---|---|---|
| 1. Visual UI | People first | The H1, byline, the lead (a self-contained answer in the first 100 words), summary sentences, direct answers, key facts and comparison tables. Little else: clear typography and low content density keep the page uncluttered and bounce rates down | The page's normal markup, inside `<main>` |
| 2. Semantic overlays | People on request; crawlers on page load | The deep context: methods, evidence, edge cases, accountability, local footprint, and the change log | Native `<details>` and `<summary>` accordions, or a `<dialog>` whose content is in the DOM at load |
| 3. JSON-LD graph | Search engines, knowledge graphs and AI systems only | The page's entities and how they relate: organisation, offerings, people and their credentials, article, places, products, reviews, and the topics it's about | One `<script type="application/ld+json">` holding an `@graph`, generated from data |

## Procedure

1. **Find the templates.** For each page type, find how it renders (static, server or client) and where its data comes from. If Tier 2 or Tier 3 would exist only after JavaScript runs, fix rendering first (`auditing-site-seo`).
2. **Build Tier 1 into the template.** Wrap the content in `<main>`, with navigation in `<nav>` and the site footer in `<footer>`, so parsers can tell content from page chrome. Inside it, in this order:
   - the H1 and the byline, which links the author and reviewer to their author pages
   - a lead block, so the first 100 words answer the primary query; no hero banner, carousel or promotion before it
   - the summary sentences
   - the answer blocks (a question heading plus an answer paragraph), and tables with header cells and no merged cells
   - the related-links block at the end of the content (`mapping-topic-clusters`)

   Use the project's own components and styles. [assets/three-tier-template.html](assets/three-tier-template.html) shows the target markup.
3. **Build Tier 2.** Add one `<details>` per deep-dive group. Give each a `<summary>` saying what opening it reveals, and real headings and paragraphs inside. Its content must be in the server HTML: never fetch it when the accordion opens. Style it so it reads as part of the page. On core pages, add the template's change-log accordion (`maintaining-content-freshness`).
4. **Build Tier 3** following [references/structured-data.md](references/structured-data.md). Generate one `@graph` per page from the brand-facts file (`establishing-eeat-signals`) and the page's own fields. The graph needs:
   - a stable, absolute `@id` for each node
   - every node it refers to defined on the page
   - only facts the page shows; the organisation and people may also carry facts that their own about or author page shows
   - `about` and `mentions` for the topics the page covers, each with a `sameAs` to its Wikidata or Wikipedia entry
   - credentials (`hasCredential`) for authors and reviewers, and the offering's `audience`, from the brand facts
   - dates from the page's single date source (`maintaining-content-freshness`)

   Serialise it in the server render, with every `<` escaped.
5. **Fill it in** with the page's content (`writing-answer-first-content`). [assets/example-nexus-labs.html](assets/example-nexus-labs.html) is a complete worked example of all three tiers.
6. **Validate** a production build from the repo root:
   ```bash
   python3 .agents/skills/auditing-site-seo/scripts/check_page.py <url-or-built-html> --facts <brand-facts.json>
   ```
   Fix every JSON-LD and brand-facts warning. Then put one URL per template through Google's Rich Results Test and the Schema Markup Validator. Repeat until both are clean.
7. **Roll out template by template,** not page by page. After each template, run step 6 again on one of its URLs.

## Checks
- The checker finds the `<details>` text and the JSON-LD in the raw HTML, and reports no JSON-LD, date, lead, table or brand-facts warnings.
- The Rich Results Test shows the intended items with no errors.
- Every fact in the graph appears on the page, or, for the organisation and people, on their own linked page.

## Never
- Put facts in Tier 3, in `display: none` blocks or in bot-only HTML that people can never see. Google treats markup for hidden content as spam, and serving bots different content is cloaking. Accordion content is fine, because people can open it.
- Load Tier 2 content on click, or render the JSON-LD only in the browser.
- Reuse one `@id` for different entities, or put properties on types that don't define them. The checker flags the common cases.
- Hand-write the graph page by page. Generate it, so every page stays consistent.
- Expect FAQ or HowTo rich results from Google. FAQ results are limited to government and health sites, and HowTo results are retired.

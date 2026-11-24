---
name: validating-search-schema
description: Creates or repairs schema markup and structured data in each page template as one JSON-LD graph per page, with stable entity IDs and only facts readers can see, then validates it. Use for article, product, FAQPage or organisation schema, conflicting plugin output, or pages not eligible for rich results. Not for page copy (optimising-answer-passages).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Validating search schema

Build or repair a page's structured data so that it describes the real entity, matches what readers can see, and qualifies for the features the page can actually get. It's Tier 3 of the three-tier page (`optimising-answer-passages`): the entities and how they relate, for search engines, knowledge graphs and AI systems. It adds structure, never new facts.

## Procedure

1. **Inspect what's there.** Fetch the rendered page, and read its existing markup, including what plugins, the theme and the tag manager output. Identify the actual entity (an organisation, person, product, place or article) and the search feature the page is meant for, if any.
2. **Check the engine's current rules** for that feature: the supported types, and the required and recommended properties, in Google's search documentation and [references/structured-data.md](references/structured-data.md). Note the features Google limits or has retired, such as FAQ and HowTo results.
3. **Map each property to evidence a reader can see,** on the page or in its chrome (byline, breadcrumb, footer). The organisation and people may also carry facts that their own linked about or author page shows. Leave out any price, rating, qualification or address the reader can't see.
4. **Build one graph per page,** generated in the template from the brand facts (`building-search-authority`) and the page's own fields:
   - a stable, absolute `@id` for each entity, reused for that entity on every page, with distinct IDs for the organisation, author, page and branch
   - every node it refers to defined on the page
   - `sameAs` only for exact identity profiles, such as the Wikidata item or the LinkedIn page, never a bare domain
   - `about` and `mentions` from the topic map, credentials as `hasCredential`, and each offering's `audience`
   - dates from the page's single date source (`maintaining-content-freshness`)
5. **Resolve conflicts at the source.** When a plugin, theme or tag manager outputs nodes of its own, configure or filter that source so the page has one graph, rather than adding a second one.
6. **Apply or supply the smallest useful JSON-LD block,** and say where in the template it goes. Serialise it in the server render, escaping every `<` as `\u003c`.
7. **Validate** a production build from the repo root:
   ```bash
   python3 .agents/skills/auditing-technical-seo/scripts/check_page.py <url-or-built-html> --facts <brand-facts.json>
   ```
   Then check the syntax and vocabulary with the Schema Markup Validator, and Google feature eligibility with the Rich Results Test. Check the values on the rendered page. Label any test you couldn't run as pending.
8. **Roll out template by template,** not page by page, and repeat step 7 on one URL of each template. `optimising-answer-passages/assets/example-nexus-labs.html` is a complete, valid graph to compare against.

## Checks
- The checker reports no JSON-LD, date or brand-facts warnings. The Schema Markup Validator and the Rich Results Test show no errors, or are labelled pending.
- Every fact in the graph appears on the page, or, for the organisation and people, on their own linked page.
- Each page has exactly one graph, and no plugin duplicates it.

## Never
- Mark up facts readers can't see, or content hidden with `display: none` or served only to bots. Google treats markup for hidden content as spam, and serving bots different content is cloaking.
- Reuse one `@id` for different entities, or put properties on types that don't define them. The checker flags the common cases.
- Hand-write the graph page by page, or render it only in the browser.
- Expect FAQ or HowTo rich results from Google. FAQ results are limited to government and health sites, and HowTo results are retired.

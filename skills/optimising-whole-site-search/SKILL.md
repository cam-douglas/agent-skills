---
name: optimising-whole-site-search
description: Coordinates a full SEO, AEO and GEO audit and rollout across a whole site, from a URL inventory and baseline to prioritised fixes and a ledger of every page. Use to improve or audit SEO and decide what to fix first, or for a relaunch or multi-template project. Not for one failing page (auditing-technical-seo).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Optimising whole-site search

Coordinate SEO, AEO and GEO work across a whole site until every URL is edited, drafted, kept, excluded or blocked, with evidence. Audit before editing: one blocker outweighs every copy fix, whether it's a stray `noindex`, content that appears only after JavaScript runs, or a blocked crawler. This skill owns the plan, the scorecard and the URL ledger. The other search skills own the fixes.

The work looks through four lenses:
- **SEO:** ranking for queries
- **GEO:** being cited and summarised by AI answer engines
- **AEO:** being the extracted direct answer, including by voice assistants
- **E-E-A-T:** being trusted

It scores ten capabilities that decide whether AI systems retrieve, trust and cite a site. [references/search-landscape.md](references/search-landscape.md) defines the lenses and the capabilities, and how AI answers pick their sources. Read it when you explain findings or set priorities.

## Procedure

1. **Set the scope.** Copy [assets/site-plan.md](assets/site-plan.md) to `docs/seo/site-plan-YYYY-MM-DD.md`. Record the domain, the audiences, the locales and the goal (leads, sales, bookings or citations), then fill in its project map:
   - the framework, and how each route renders (static, server or client)
   - the page templates, and where their content comes from (files, a CMS or a database)
   - existing SEO code: head and meta helpers, sitemap and robots generators, JSON-LD, analytics
   - the production URL, and the command that serves a production build locally
   - the entity behind the site (organisation, offerings, people, locations), and any YMYL topics
2. **Inventory every URL.** Reconcile the sitemaps, the crawlable links, and the CMS records or repository routes. Group the URLs by template in the plan's ledger. List the orphans (URLs nothing links to) and the intended exclusions (private, duplicate or utility pages), each with its reason.
3. **Take the baseline** with `measuring-search-visibility`, before changing anything.
4. **Check one URL per template,** against production or a local production build, never the dev server:
   ```bash
   python3 .agents/skills/auditing-technical-seo/scripts/check_page.py <url-or-built-html> [more ...]
   python3 .agents/skills/auditing-technical-seo/scripts/check_page.py --robots <site-root-url>
   python3 .agents/skills/auditing-technical-seo/scripts/check_page.py --sitemap <sitemap-url> <one URL per template>
   ```
   The checker reads raw HTML without running JavaScript, as many AI crawlers do. It reports indexing and snippet directives, the lead, answers, tables, links, JSON-LD and dates. Once a brand-facts file exists, add `--facts <path>` to compare each page with it. Exit code 1 means a blocker.
5. **Fill in the scorecard** from evidence only. Then write the backlog in order: blockers, then high-impact items, then improvements. Each item names the URLs or template, the evidence, the fix, the skill that owns it, and how to check it.
6. **Route each item:**

   | Item | Owner |
   |---|---|
   | Crawl, rendering, indexing, robots.txt, redirects, migrations, speed | `auditing-technical-seo` |
   | Intent, choice of URL, clusters, titles, headings, internal links | `mapping-search-content` |
   | Answers, the lead, FAQs, tables, page tiers 1 and 2 | `optimising-answer-passages` |
   | JSON-LD, entity IDs, rich results | `validating-search-schema` |
   | Brand facts, authors, credentials, first-party proof, trust pages | `building-search-authority` |
   | AI answers that misstate, overlook or cite a competitor; off-site mentions | `improving-ai-citations` |
   | Local, shopping, multilingual, news, image and video search | `optimising-search-verticals` |
   | Dates, change logs, sitemap `lastmod`, stale pages | `maintaining-content-freshness` |
   | Baselines, reports, citation rates | `measuring-search-visibility` |

7. **Pilot, then roll out.** Fix a template's pilot URLs first and re-check them. Then apply the same fix to every URL that uses the template. With write access, apply the authorised edits. With read-only access, supply the replacements keyed by URL.
8. **Checkpoint in batches.** After each batch, update the ledger: each URL is edited, drafted, kept, excluded or blocked, with its evidence. Carry on until no discovered URL is left without a status.
9. **Re-check** every changed template with the checker. Then put one URL per template through Google's Rich Results Test and the Schema Markup Validator, either with a browser tool or by asking the owner. Log the before and after.
10. **Hand over.** Finish the plan's list of owner-only steps:
    - verifying Search Console and Bing Webmaster Tools, and submitting the sitemap
    - the Google Business Profile and review platforms
    - the CDN or firewall's bot settings
    - analytics access
    - the monthly AI citation panel

    Return the ledger's counts by status, with the evidence, the retests and any coverage gaps. Measure again with `measuring-search-visibility` once the changes have been recrawled.

## Checks
- Every discovered URL has a ledger status and evidence, and the counts add up to the inventory.
- `check_page.py` exits 0 for every template's URL, and for `--robots` and `--sitemap`.
- Every backlog item has evidence and a check. Every blocker is either fixed or handed to the owner.

## Never
- Edit copy while a blocker stands.
- Audit the dev server or a client-rendered preview. Crawlers see the production HTML.
- Allow or block AI crawlers without the owner's decision. Being cited and being trained on are separate choices, made through separate crawlers.
- Promise rankings or AI citations. Report what changed and what was measured.
- Mark a URL done without evidence, or leave URLs out of the ledger so the counts look complete.
- Use tactics Google's spam policies ban: hidden or bot-only text, link schemes, doorway pages, or mass-produced pages for keyword variants.

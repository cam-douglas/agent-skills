---
name: maintaining-content-freshness
description: Keeps a site's core pages verifiably current, with one date source feeding visible updated dates, JSON-LD and sitemap lastmod, dated change logs, prices and figures rendered from data, IndexNow pings and a stale-page report. Use when a page goes out of date, or when adding last-updated dates or fixing sitemap dates. Not for rewriting copy (optimising-answer-passages).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Maintaining content freshness

Search engines and live-search AI answers favour pages that are demonstrably current, and they read freshness from dates: the visible "Updated" line, `dateModified` in the JSON-LD and `lastmod` in the sitemap. This skill makes those dates true and automatic. Each substantive change is recorded once, every date reads from that record, each change is noted on the page, and engines are told. Nothing ever makes a page look fresher than it is.

## Procedure

1. **Pick the core pages and their cycles.** Copy [assets/freshness-plan.md](assets/freshness-plan.md) to `docs/seo/freshness.md`. List the pages whose accuracy matters most (pillar guides, docs, pricing and product pages, YMYL pages, location pages), and give each group a review cycle, for example:
   - pricing and availability: monthly, and on every change
   - docs: every release
   - YMYL: every 6 to 12 months, with a qualified reviewer
   - evergreen guides: every 12 months
2. **Create one date source per page:** `published`, `updated` (for substantive changes only) and, on reviewed pages, `reviewed`. Use the CMS's fields or the frontmatter, following [references/freshness-recipes.md](references/freshness-recipes.md). Never derive `updated` from file modification times or deploys, which change on typo fixes and rebuilds. Git commit dates can check it, not replace it.
3. **Render every date from it:**
   - the visible byline, "Published [date] · Updated [date]", in `<time datetime>` elements near the top
   - JSON-LD `datePublished` and `dateModified` on the article, and `lastReviewed` on the WebPage node
   - the sitemap's `lastmod`
   - the feed's `updated`, if there is an RSS or Atom feed
4. **Add a change log** to each core page: the template's "What changed" accordion (`optimising-answer-passages`), newest first, with one dated line per substantive update that says what changed. On docs, link the release notes.
5. **Automate the data-driven facts.** Prices, plans, specifications, version numbers, opening hours and statistics render from their source of truth (the brand facts, the product database, the CMS or the release manifest) at build or request time, never as copies typed into prose. When one of those values changes, set the page's `updated` date and add a change-log line, automatically where the build can tell.
6. **Tell the engines.**
   - Keep the sitemap's `lastmod` accurate, and have the owner submit the sitemap in Search Console and Bing Webmaster Tools.
   - On each deploy, send the URLs whose content changed to IndexNow, which Bing and several other engines accept. Google doesn't use IndexNow; it reads the sitemap.
   - Never ping unchanged URLs.
7. **Guard it in CI.** Fail or warn the build when a page's `updated` date is earlier than `published` or in the future, when `updated` changed without a change-log line, or when the visible date, the JSON-LD and the sitemap disagree. The recipes have a sketch.
8. **Schedule the stale-page report,** weekly or monthly, in CI or as a scheduled task:
   ```bash
   python3 .agents/skills/auditing-technical-seo/scripts/check_page.py --sitemap <sitemap-url> --stale-days <cycle in days>
   ```
   File each stale URL as a review task. A review either updates the content (a new `updated` date and change-log line) or confirms it's still right (a new `reviewed` date only).

## Checks
- `check_page.py --sitemap <sitemap-url> <one URL per template>` reports no missing, future or build-time `lastmod` values, and no date warnings on the pages.
- A test edit to a core page's data source changes its visible date, `dateModified`, `lastmod` and change log, and a typo fix changes none of them.
- The stale-page report is scheduled, and its last run's tasks are filed.

## Never
- Change a date without a substantive change to the content, or stamp every `lastmod` with the build time.
- Regenerate or reword pages just to make them look updated. That's scaled content abuse.
- Remove the published date to hide a page's age, or show a date in the future.
- Ping IndexNow for URLs that didn't change.

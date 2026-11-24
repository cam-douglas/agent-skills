---
name: auditing-technical-seo
description: Traces why a page is missing from Google or not indexed by comparing it with a healthy page, through redirects, robots.txt, noindex, a wrong canonical, sitemaps and the HTML crawlers get without JavaScript. Use for indexing problems, domain moves and redirects, slow templates, single-page apps or blocked AI crawlers. Not for page content (mapping-search-content).
compatibility: scripts/check_page.py needs Python 3.8+ (standard library only) and network access to the pages it checks.
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Auditing technical SEO

Find out why a page can't be crawled, rendered, indexed or quoted, prove it, and fix the first verified failure. Diagnose by comparison: set the failing URL beside a healthy sibling from the same template, and look for what differs. Until a page can be fetched, indexed and quoted, no content work counts.

## Procedure

1. **Pick the pair:** the failing URL, and a healthy sibling from the same template that's indexed and ranking.
2. **Trace the path.** Start from a crawlable link on another page, and follow the URL through each status code and redirect to the final page. Each redirect is a single 301 hop to an equivalent live page, and the final page returns 200.
3. **Run the checker** on both URLs, robots.txt and the sitemap, against production or a local production build:
   ```bash
   python3 scripts/check_page.py <failing-url> <healthy-url>
   python3 scripts/check_page.py --robots <site-root-url>
   python3 scripts/check_page.py --sitemap <sitemap-url> <failing-url>
   ```
   It fetches raw HTML without running JavaScript, as many AI crawlers do. It reports the status, `noindex` and snippet directives, the canonical, an empty app root, thin text and JSON-LD problems. `--robots` shows which search and AI crawlers robots.txt lets in. `--sitemap` reports `lastmod` problems and compares the page's `dateModified` with its `lastmod`. Exit code 1 means a blocker.
4. **Check the rest** with [references/technical-baseline.md](references/technical-baseline.md): the `X-Robots-Tag` header, snippet controls, the sitemap entry, hreflang, and the text and links the mobile render shows.
   - A URL that robots.txt blocks is never fetched, so crawlers never see its `noindex`. To drop a page from the index, allow crawling and use `noindex`.
5. **Confirm what the engine did,** in the owner's tools when they're available:
   - Search Console's URL Inspection: the index status, Google's selected canonical, the last crawl and the rendered HTML
   - Bing Webmaster Tools' URL inspection

   Keep the live fetch and the indexed state apart: the index changes only after a recrawl.
6. **Fix rendering first** if the content, the Tier 2 text, the links or the JSON-LD exist only after JavaScript runs. Follow [references/server-rendering.md](references/server-rendering.md).
7. **Handle the special cases** with the baseline:
   - **Migrations:** map every old URL to its equivalent live page (never the home page), with one 301 hop each. Update the internal links, canonicals and sitemaps, and keep the map.
   - **Slow templates:** tell field data (Search Console, the Chrome UX Report) from lab tests (Lighthouse), and fix what the field data shows at the 75th percentile.
   - **Crawler access:** keep private paths blocked. Treat search and training crawlers separately, such as OAI-SearchBot against GPTBot, and leave the choice to the owner. Check the CDN or firewall's bot settings, and the server logs.
8. **Fix the first verified failure in scope,** or supply the exact patch. Then retest the page and its healthy control. Record two results separately: the live fetch now, and the index status after the recrawl.

## Checks
- The failing URL and its control both pass the checker, or each remaining warning is explained.
- The result records the live fetch and, after the recrawl, the index status and selected canonical, as separate results.
- Every redirect in a migration map is one 301 hop to an equivalent page that returns 200.

## Never
- Block a URL in robots.txt to remove it from the index.
- Change several things at once before retesting. Fix one verified failure, then retest.
- Redirect removed pages to the home page in bulk. Engines treat those redirects as soft 404s.
- Serve crawlers different content from users, or treat dynamic rendering as a permanent fix.
- Allow or block AI crawlers without the owner's decision.

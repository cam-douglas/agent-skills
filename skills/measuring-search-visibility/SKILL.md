---
name: measuring-search-visibility
description: Measures SEO, AEO and GEO results for a fixed set of URLs, with equal before-and-after windows, raw counts and denominators, and a repeatable AI citation panel. Use for a baseline before a relaunch, a report on organic clicks or search traffic, the share of AI answers linking to the site, or evaluating a release. Not for fixing a wrong AI answer (improving-ai-citations).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Measuring search visibility

Measure search, answer and AI-citation outcomes, so that each change is judged on numbers rather than impressions. Every figure carries its source, its dates, its raw count and its denominator, and missing data stays unknown.

## Procedure

1. **Define the measurement** in a copy of [assets/visibility-report.md](assets/visibility-report.md), at `docs/seo/visibility-YYYY-MM-DD.md`:
   - the URL cohort: the URLs a change touched, or a fixed set of pages
   - the market and locale
   - the conversion that counts, such as a lead, sale or booking
   - the release date, and the date the change was recrawled
2. **Choose equal windows** with matching weekdays, starting after the recrawl, for example the 28 days before against the 28 days after. Note any holidays, seasonal effects and site-wide changes inside either window.
3. **Take each metric from its own source:**
   - impressions, clicks and average position from Google Search Console and Bing Webmaster Tools. Google counts AI Overviews and AI Mode impressions within the Web totals, not separately.
   - referral sessions from analytics, including those from chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai
   - qualified outcomes from the CRM
4. **Run the AI citation panel.** Ask a fixed list of 10–20 questions from the topic map (`mapping-search-content`), in the same engines, modes and locales each time, in fresh sessions with no history. For each check, record:
   - whether an AI feature appeared
   - whether the brand was mentioned
   - whether the answer linked to an owned URL, and which
   - whether its claims about the brand are accurate
   - capture failures, such as timeouts and refusals

   The owner runs the panel, or an agent with a browser tool.
5. **Calculate the citation rate.** Owned-link exposure = completed checks with an owned link ÷ all completed checks, counting checks where no AI feature appeared. Count each check once, and list timeouts and failures separately, outside the denominator.
6. **Report** each metric's source, dates, raw counts, denominator and change, and end with the next decision. Keep missing data as unknown. Call a before-and-after difference an association, unless a controlled comparison (a holdout cohort or a staggered rollout) shows the impact.

## Checks
- Every number has a source, its dates, a raw count and a denominator.
- The windows are equal and weekday-matched, and the panel used the same engines, modes and locales both times.
- Timeouts and failures are listed, and none is counted as a miss.

## Never
- Fill missing data with estimates, or compare windows of different lengths.
- Count a timeout as a miss, or drop the no-feature results from the denominator.
- Present an association as proof of impact.
- Access analytics, Search Console or the CRM unless the owner has granted access.

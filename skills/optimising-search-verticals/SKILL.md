---
name: optimising-search-verticals
description: Optimises specialist search surfaces by reconciling Google Business Profiles, Merchant Center feeds, hreflang variants, news, image and video pages with what the page shows, through to the intended action. Use for local search and Maps, shopping feeds, multilingual sites, or news, image or video results. Not for general structured data (validating-search-schema).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Optimising search verticals

Make each specialist search surface show the same facts as the page, and lead to the intended action: local results and Maps, shopping, language and region variants, news, images and video. Most failures are mismatches between a profile or feed, the page, and its markup, or a broken path from the result to the action.

## Procedure

1. **Choose the surfaces** that matter for the business and its markets, and list the record behind each: the Google Business Profile and other local listings, the Merchant Center feed, the language variants, the news, image or video pages.
2. **Reconcile each surface** with [references/vertical-checks.md](references/vertical-checks.md):
   - **Local:** the location, service area, hours, phone number and booking links match across the verified profiles, the location page and its LocalBusiness markup. Tell an area the business serves apart from a staffed branch.
   - **Shopping:** each variant's ID, market, price, currency, stock and returns match across the inventory, the feed, the page and the markup.
   - **Multilingual:** for every variant, the final URL, the canonical, the reciprocal hreflang links, the page's language and the checkout currency agree.
   - **Images and video:** the assets are crawlable, with informative alt text, and each video has a watch page with its thumbnail and captions.
   - **News:** original reporting, a byline that links to an author page, and accurate published and updated dates.
3. **Trace each surface to the action.** Follow a result through its landing page to the intended action (a call, booking, purchase or sign-up), and note every break.
4. **Apply or draft the exact correction** in the page, the markup (`validating-search-schema`), the feed or the profile. Draft profile and feed changes for the owner when they need the owner's sign-in.
5. **Return,** for each market and surface, the affected URL or record, the evidence, the correction and the retest. List any missing feed or profile data as questions for the owner.

## Checks
- Each surface's facts match across the profile or feed, the page and the markup.
- A test result on each surface reaches the intended action without a break.
- Every language variant lists all the others and itself, and each one links back.

## Never
- Claim a staffed location where there's only a service area, or create location pages for places without a real presence.
- Show a price, stock level or rating in a feed or the markup that the page doesn't show.
- Redirect visitors by IP address or browser language without letting them choose another version.
- Sign in to, or change, the owner's profile or feed without their approval.

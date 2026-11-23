# Freshness plan: [site]

Save as `docs/seo/freshness.md`. Updated YYYY-MM-DD.

## Date source
- Where each page's dates live: [frontmatter fields, CMS fields or database columns]
- Fields: `published`, `updated` (substantive changes only), `reviewed` (optional), and the change-log entries
- What counts as substantive: [new or changed facts, prices, steps, advice or recommendations; not typo, style or layout fixes]

## Page groups and cycles

| Group | Pages (pattern or list) | Review cycle (days) | Reviewer | Data-driven facts and their source |
|---|---|---|---|---|

## Notification
- Sitemap URL: [url], submitted in Search Console and Bing Webmaster Tools on [date] (owner)
- IndexNow: [sent by the deploy, a plugin or the CDN], key file at [url], key in the `INDEXNOW_KEY` environment variable

## Automation
- CI date guard: [workflow or script path]
- Stale-page report: [schedule], `check_page.py --sitemap [url] --stale-days [n]`, tasks filed in [tracker]

## Review log

| Date | Page | Outcome (updated or confirmed) | By | Change-log line |
|---|---|---|---|---|

# Freshness recipes

Read this at steps 2 to 8. Adapt each recipe to the project's framework and CMS; the field names matter less than having one source for every date.

## Contents
- A date source in frontmatter
- Rendering the dates
- Sitemaps by framework
- Change logs
- Data-driven facts
- IndexNow on deploy
- A CI date guard
- Scheduling the stale-page report

## A date source in frontmatter
```yaml
title: Bookkeeping for sole traders
published: 2026-03-02
updated: 2026-11-20        # substantive changes only
reviewed: 2026-11-20       # optional: checked and still right
changes:                   # newest first; the first entry's date equals `updated`
  - date: 2026-11-20
    note: Prices updated for 2026, and a comparison with spreadsheets added.
  - date: 2026-03-02
    note: First published.
```

In a CMS, add the same fields to the content type. Most CMSs and WordPress set a "modified" timestamp on every save, including typo fixes, so keep a separate field the editor sets only for a substantive update, and read the dates from it.

## Rendering the dates
```html
<p class="byline">Published <time datetime="2026-03-02">2 March 2026</time> ·
  Updated <time datetime="2026-11-20">20 November 2026</time></p>
```

The JSON-LD reads the same fields: `datePublished` from `published`, `dateModified` from `updated` (or `published` if there's no update), and the WebPage's `lastReviewed` from `reviewed`. Write them in ISO 8601, with a time zone if you include a time.

## Sitemaps by framework
- **Next.js, App Router:** in `app/sitemap.ts`, return `{ url, lastModified: page.updated ?? page.published }` for each page, from the same content source the pages use.
- **Astro:** in `@astrojs/sitemap`'s `serialize(item)` option, look up the page by `item.url` and set `item.lastmod` from its `updated` date.
- **Hugo:** set `[frontmatter] lastmod = ["lastmod", "date"]` in the site configuration, so `.Lastmod` comes from the frontmatter rather than from file or Git times, and keep the frontmatter's `lastmod` as the `updated` field.
- **WordPress:** have the SEO plugin's sitemap and schema read the substantive-update field through its filters, instead of the post's modified time.
- **Any stack:** omit `<priority>` and `<changefreq>`, which Google ignores. Keep `lastmod` only if it's accurate: a wrong `lastmod` is worse than none.

## Change logs
Render the frontmatter's `changes` list into the template's "What changed" accordion: `<time datetime>` plus the note, newest first. On documentation, also link the release notes for the version each change belongs to.

## Data-driven facts
- Render prices, plans, specifications, version numbers and opening hours from their data source, never from copies in prose.
- Keep a list of which pages use which data fields (a build-time map, or a search for each field's key).
- When a data change goes through review, the same change updates `updated` and adds a `changes` entry on every page that uses the field. A CI check can compare the data file's diff with those pages' frontmatter.

## IndexNow on deploy
1. Generate a key of 8 to 128 hexadecimal characters, store it in the `INDEXNOW_KEY` environment variable, and serve it as a text file at `https://example.com/<key>.txt` whose content is the key.
2. After each deploy, collect the URLs whose `updated` date changed in this deploy, and post them:

```bash
curl -sS -X POST "https://api.indexnow.org/indexnow" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d "{\"host\":\"example.com\",\"key\":\"$INDEXNOW_KEY\",\"keyLocation\":\"https://example.com/$INDEXNOW_KEY.txt\",\"urlList\":[\"https://example.com/bookkeeping/\"]}"
```

A 200 or 202 response means the URLs were accepted. Some CDNs and SEO plugins can send these pings for you; use one sender, not two.

## A CI date guard
For each content file changed in the pull request, check that:
- `published` ≤ `updated` ≤ today, and `reviewed` ≤ today
- if `updated` changed, the first `changes` entry has that date
- if the body changed substantially (more than a few words) but `updated` didn't, the build warns and asks the author to decide

Then build the site, and run the checker on the built sitemap and one built page per template. It warns when most `lastmod` values share one timestamp, the sign of a build-time stamp:

```bash
python3 scripts/seo/check_page.py --sitemap dist/sitemap.xml dist/<page>/index.html
```

## Scheduling the stale-page report
The `.agents/skills` links point at the agent's local copy of the skills and aren't committed, so CI can't use them. To run the checker in CI, copy `check_page.py` into the repo, for example at `scripts/seo/check_page.py`. It needs only Python's standard library.

```yaml
# .github/workflows/stale-pages.yml
name: Stale pages
on:
  schedule:
    - cron: "0 6 * * 1"   # Mondays, 06:00 UTC
  workflow_dispatch:
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 scripts/seo/check_page.py --sitemap https://example.com/sitemap.xml --stale-days 365
```

The job fails only when the sitemap can't be read. File each URL it lists as stale as a review task. Without CI, an agent's scheduled task or the owner can run the same command on the same cycle.

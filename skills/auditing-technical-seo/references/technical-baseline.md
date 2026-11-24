# Technical baseline

Read this at step 4, and at step 7 for migrations, slow templates and crawler access. Each item says what to check and what passes. Fix blockers first: until a page can be fetched, indexed and quoted, no content work counts.

## Contents
- Indexing
- Rendering
- Crawler access
- Snippet controls
- Migrations
- On-page basics
- Speed and experience
- Site structure
- Submission
- Low priority

## Indexing (blockers)
- **Status.** Every indexable canonical URL returns 200 directly. Each redirect is a single 301 hop. A missing page returns 404 or 410, never a 200 "not found" page.
- **Directives.** Pages meant to rank have no `noindex` in `<meta name="robots">`, `<meta name="googlebot">` or the `X-Robots-Tag` header. A staging `noindex` that shipped to production is a common cause.
- **Canonical.** One absolute `<link rel="canonical">` per page, pointing at itself unless the page is a deliberate duplicate. It matches the sitemap URL and the internal links: same protocol, host and trailing-slash form.
- **Sitemap.** An XML sitemap lists every indexable canonical URL and nothing else, and robots.txt names it in a `Sitemap:` line. Its `lastmod` values are `maintaining-content-freshness`'s job.

## Rendering (blockers)
Many AI crawlers fetch HTML without running JavaScript, including OpenAI's and Anthropic's. Googlebot does render it, but later and not always. So the main content, the Tier 2 `<details>` text, the internal links and the JSON-LD must all be in the HTML the server sends.
- **Check.** `check_page.py` flags pages whose raw HTML holds little text, and names an empty app root such as `<div id="root">`. To confirm, `curl -sL <url> | grep -c "<a phrase from the page>"` must print at least 1.
- **Fix.** Use static generation, server rendering or prerendering in the project's framework, following `server-rendering.md`. Never serve crawlers different HTML from users.

## Crawler access
`check_page.py --robots <site>` reads robots.txt the way RFC 9309 does: it uses the groups that name the crawler, otherwise `*`, then the longest matching rule.

| Token | Operator | Feeds | If blocked |
|---|---|---|---|
| Googlebot | Google | Search, AI Overviews, AI Mode | Gone from Google, AI answers included |
| Google-Extended | Google | Gemini training and grounding | Search and AI Overviews are unaffected |
| Bingbot | Microsoft | Bing, Copilot, and engines built on Bing's index | Gone from Bing and Copilot |
| OAI-SearchBot | OpenAI | ChatGPT search | Not shown as a ChatGPT search source |
| ChatGPT-User | OpenAI | Pages a ChatGPT user asks for | Can't be opened on request |
| GPTBot | OpenAI | Model training | Not used for training; search is unaffected |
| Claude-SearchBot | Anthropic | Claude's search | Not shown as a Claude search source |
| Claude-User | Anthropic | Pages a Claude user asks for | Can't be opened on request |
| ClaudeBot | Anthropic | Model training | Not used for training |
| PerplexityBot | Perplexity | Perplexity's index and answers | Not cited by Perplexity |
| Perplexity-User | Perplexity | Pages a Perplexity user asks for | Can't be opened on request |
| Applebot | Apple | Siri and Spotlight | Gone from Siri and Spotlight |
| Applebot-Extended | Apple | Apple's model training | Siri and Spotlight are unaffected |
| Amazonbot | Amazon | Alexa answers and Amazon services | Not used for Alexa answers |
| CCBot | Common Crawl | An open corpus many models train on | Left out of that corpus |

- **The owner decides.** Being cited (search crawlers) and being trained on (training crawlers) are separate choices. Allowing the search crawlers while blocking the training ones is a common, consistent setting.
- **robots.txt isn't the only gate.** CDNs and firewalls can block AI crawlers by default (Cloudflare does on newer domains). Ask the owner to check the CDN's bot settings, and look for these tokens in the server logs, with the status codes they got.

## Snippet controls
Google applies the same preview controls to snippets, AI Overviews and AI Mode. Remove these from content meant to be quoted:
- `nosnippet` or `max-snippet:0`, in the robots meta tag or the `X-Robots-Tag` header
- `data-nosnippet` on summary or answer elements

Use them only on text that must never be quoted.

## Migrations
A domain move, a URL restructure or a platform change keeps rankings only if every old URL leads to its equivalent.
- **The map.** List every old URL (from the sitemap, analytics, Search Console and backlinks) against its equivalent new URL. A page with no equivalent returns 410, or redirects to the closest real match. Never send them all to the home page, which engines treat as soft 404s.
- **The redirects.** One 301 hop from each old URL to its new URL, kept in place for at least a year.
- **Everything else follows.** Internal links, canonicals, hreflang, sitemaps and the JSON-LD `@id`s point at the new URLs directly, not through redirects.
- **The owner's tools.** For a domain move, the owner uses Search Console's Change of Address tool and submits the new sitemap. Bing Webmaster Tools has its own site move tool.
- **Check:** for a sample of old URLs, `curl -sI <old-url>` shows one 301 whose `Location` is the equivalent page, and `check_page.py` on that page reports status 200. Then watch Search Console's indexing reports for both sites until the old URLs drop out.

## On-page basics
- **Title.** Unique, about 50–60 characters, with the primary query near the start and the brand at the end.
- **Meta description.** Unique, about 120–160 characters, and summarising the answer. Google may rewrite it.
- **Headings.** One H1 that states the topic. H2 and H3 follow in order, and are phrased as questions where a section answers one.
- **Landmarks.** The main content sits in `<main>`, or in one `<article>`, with navigation in `<nav>` and the site footer in `<footer>`, so parsers can tell content from page chrome. Nothing promotional comes before the lead.
- **Language.** `<html lang>` is set (for example `en-AU`). Language and region variants carry hreflang links that point both ways, plus `x-default`.
- **URLs.** Descriptive, lowercase and hyphenated, with no session IDs. They stay stable; when one must change, it redirects.
- **Images.** Every content image has descriptive alt text. Every chart has a data table or a sentence stating its numbers.
- **Mobile.** A viewport meta tag, and nothing covering the content on mobile.
- **Sharing.** Open Graph and Twitter card tags (title, description, image) are nice to have.

## Speed and experience
- **Core Web Vitals,** at the 75th percentile of field data: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. Field data is in Search Console or PageSpeed Insights; Lighthouse gives lab numbers.
- **HTTPS** on every URL, with HTTP redirecting to it by 301. No mixed content. Add HSTS once HTTPS is stable.

## Site structure
- Important pages are within about three clicks of the home page.
- Breadcrumbs appear on deep pages, and link text describes its target.
- Topic clusters, a glossary and location pages follow the topic map (`mapping-search-content`). Pillar and cluster pages link to each other.
- There are no orphans: every page in the sitemap has internal links to it.
- Each URL has one intent. When two URLs compete for one intent, merge them, or redirect one to the other.

## Submission
- **Submit the sitemaps** in Google Search Console and Bing Webmaster Tools. This is an owner step.
- **Dates, `lastmod`, change logs and IndexNow** belong to `maintaining-content-freshness`.

## Low priority
- **`llms.txt`.** A proposed file that lists a site's key pages for LLMs. No major search or AI engine has said it uses one. Add it, if at all, only after everything above passes.
- **Meta keywords.** Google ignores them, so skip them.

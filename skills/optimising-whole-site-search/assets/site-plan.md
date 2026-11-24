# Site search plan: [site], YYYY-MM-DD

Status: IN PROGRESS | DONE · Lead: [agent or person] · Production URL: [url]

Save as `docs/seo/site-plan-YYYY-MM-DD.md`. Scope: [domain, audiences, locales] · Goal: [leads, sales, bookings or citations]

## Project map

| Item | Finding |
|---|---|
| Framework, and the rendering mode of each route (static, server, client) | |
| Page templates, and where their content comes from | |
| Existing SEO code: head and meta, sitemap, robots, JSON-LD, analytics | |
| Production URL, and the command that serves a local production build | |
| Entity: the organisation, its core offerings, people and locations | |
| Audiences, and which topics are YMYL | |
| Brand-facts file, topic map and insight register: path, or "none yet" | |

## Checker results

| URL (one per template) | Blockers | Warnings | Notes |
|---|---|---|---|

robots.txt: [crawlers allowed and blocked; Sitemap lines]

Sitemap: [URL count, URLs without lastmod, build-time stamps, stale URLs]

## Page inventory
One row per template or key URL.

| URL or template | Primary query and intent | Page type | Tiers (1, 2, 3) | Structured data | Author and reviewer | First-party evidence | Last real update | Issues |
|---|---|---|---|---|---|---|---|---|

Gaps: [questions no page answers, URLs competing for one intent, orphan or thin pages, pages with nothing new]

## URL ledger
Every discovered URL, from the sitemaps, crawlable links and CMS records or routes. Each ends as edited, drafted, kept, excluded or blocked, with its evidence.

| URL | Template | Source (sitemap, link, CMS, route) | Orphan? | Batch | Status (pending, edited, drafted, kept, excluded, blocked) | Evidence or reason |
|---|---|---|---|---|---|---|

Counts: [discovered] = [edited] + [drafted] + [kept] + [excluded] + [blocked] + [pending]

## Scorecard

Score each criterion 0 (missing), 1 (partial) or 2 (done), and give the evidence. Rows with the E-E-A-T lens take their evidence from `docs/seo/eeat-scorecard.md` (`building-search-authority`).

| Group | Criterion | Lenses | Score | Evidence |
|---|---|---|---|---|
| Technical | Indexable, canonical and in the sitemap | SEO | | |
| Technical | One intent per URL, with the title and description matching it | SEO | | |
| Technical | Core Web Vitals pass; HTTPS; works on mobile | SEO | | |
| Technical | The owner has decided which AI crawlers to allow; the CDN doesn't block them by accident | GEO | | |
| Retrieval | **Entity definition alignment:** one name, definition, offerings and audiences, word for word on every page and profile | GEO | | |
| Retrieval | **Direct answer extraction:** a self-contained answer in the first 100 words, and answers of about 50 words under question headings | AEO, GEO | | |
| Retrieval | **Query fan-out:** how-it-works, comparison, transactional and follow-up questions answered on the right pages | GEO, AEO | | |
| Retrieval | **Structural formatting:** tables with header cells, bullet fragments, Q&A blocks, steps | AEO | | |
| Authority | **Proprietary insight:** first-party data, case studies or observations on key pages | GEO, E-E-A-T | | |
| Authority | **Semantic topology:** pillar and cluster pages, glossary, location pages, contextual internal links | SEO, GEO | | |
| Authority | **Credential anchoring:** author pages, verifiable credentials, reviewer lines, local identifiers | E-E-A-T | | |
| Authority | Trust pages: contact, address, policies, disclosures; sources cited | E-E-A-T | | |
| Graph | **External references:** profiles aligned; earned mentions on Reddit, YouTube and niche publications | GEO, E-E-A-T | | |
| Graph | **Raw content parsing:** main content, Tier 2 depth, links and JSON-LD in the server HTML | GEO, SEO | | |
| Graph | Structured data is valid and matches the visible content | AEO, SEO | | |
| Graph | **Temporal freshness:** visible dates, `dateModified` and `lastmod` agree; change logs on core pages; stale pages reviewed | GEO, SEO | | |

## Backlog

| # | Priority (blocker, high, improve) | Page or template | Issue and evidence | Fix | Skill | Check | Status |
|---|---|---|---|---|---|---|---|

## Owner-only steps

- [ ] Verify the site in Google Search Console and Bing Webmaster Tools, and submit the sitemap
- [ ] Decide which AI crawlers to allow (search and training are separate choices), and check the CDN or firewall bot settings
- [ ] Claim or update the Google Business Profile and the review platforms
- [ ] Approve the brand's one-sentence definition, its offerings and its audiences
- [ ] Supply the missing facts: [the list from the content and E-E-A-T work]
- [ ] Approve the citation plan (`improving-ai-citations`)
- [ ] Grant analytics and Search Console access, if the agent should measure
- [ ] Run the AI citation panel each month, or let an agent with a browser tool run it

## Measurement

- Baseline report, before any change (`measuring-search-visibility`): [path to docs/seo/visibility-YYYY-MM-DD.md]
- Follow-up report, after the recrawl: [path]

## Re-check log

| Date | Template or URL | Check | Before | After |
|---|---|---|---|---|

---
name: building-search-authority
description: Scores and builds E-E-A-T with trust as the gate, verifying each claim, author credential and piece of first-hand proof, and keeping the company description consistent on every page from one brand-facts file. Use for an E-E-A-T score, author bios, fact-checked bylines, trust pages, case studies or making Google trust a site. Not for off-site mentions (improving-ai-citations).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Building search authority

Prove what the brand is, who stands behind its content, and that its claims are true, then score how far each page earns trust. Work claim by claim: take each material claim, find who can substantiate it, and show evidence a reader can inspect. Without this, even the best-written page reads as anonymous, and engines can't be sure that every mention means the same entity.

Trust is the centre of E-E-A-T: without it, experience, expertise and authoritativeness count for nothing, and on YMYL topics it counts most. The overall trust score in [references/eeat-scoring.md](references/eeat-scoring.md) is gated and multiplied by trust, and rewards balance across the other three. Google treats E-E-A-T as a holistic framework, not a ranking factor or a score, so the score is for planning only.

## Procedure

1. **Classify and score the baseline.** Mark each page group as YMYL or not. Then score each page group and each key page in a copy of [assets/eeat-scorecard.md](assets/eeat-scorecard.md), at `docs/seo/eeat-scorecard.md`: every signal from evidence, then the must-passes and the overall trust score, as the scoring reference describes. Work through the gaps in its fix order: failed must-passes, then trust, then the lowest of the other three pillars.
2. **Define the entity in the brand-facts file.** Create it from [assets/brand-facts.json](assets/brand-facts.json), in the project's data folder (for example `src/data/brand-facts.json`).
   - Write the one canonical name and the names never to use, the category, and the one-sentence definition: "[Name] is a [category] that [does what] for [whom]."
   - Add each core offering with its one-sentence definition, its audience, who it's best for and not for, and its use cases.
   - Add the audience criteria: who the brand serves, and who it doesn't.
   - Fill in the rest (addresses, contact details, identifiers, certifications, memberships, profiles, policies, people and locations) from the repo, the live site and the owner. Ask the owner for every missing fact, and have them approve the definitions. Never invent one.
3. **Render every copy from it.** The footer shows the one-sentence definition on every page. Bios, the about and contact pages, each offering page's lead and the JSON-LD all read from the file, so the same wording repeats identically everywhere. Replace every hard-coded copy of these facts with a read from the file. List every public asset that restates them (profiles, directories, app stores, the press kit, slide decks) in the file's `publicAssets` register, for `improving-ai-citations` to align.
4. **Verify each material claim.** For each result, credential, certification, statistic or service promise a page makes, find who can substantiate it, and check the primary record, the real author's or reviewer's credentials, and any independent coverage. Trace syndicated or quoted copies back to their origin, and cite the origin.
5. **Anchor the people.**
   - Give each author a page at `/people/<slug>/`, or the project's own pattern, built from [assets/trust-page-templates.md](assets/trust-page-templates.md). It shows their role, degrees, certifications, industry awards, past professional work, hands-on experience, topics, external profiles and photo.
   - List each credential with its issuer, its year, and a link to the issuer's public register or directory entry that verifies it. Check each one there, or have the owner confirm it, before publishing. Show a licence or registration number only with the person's consent.
   - On every page a person wrote, add a byline with their short bio (under 50 words), linking to their author page.
   - When a non-expert, such as a copywriter, wrote the page, or its topic is YMYL, have a credentialed professional review it and sign it off. Then show "Fact checked by [name, credential] on [date]", linked to their author page.
   - Where the team lacks a qualification that a claim needs, find a qualified expert to review that point or be quoted on it, with their consent, or cut the claim.
   - Add their Person nodes, with `hasCredential`, to each page's graph (`validating-search-schema`).
6. **Make the local identifiers explicit.** Show the legal name, the business registration and tax numbers, any licences and the full address in the footer or on the contact page, and give each real location its own page. Keep the name, address and phone number identical everywhere: footer, contact page, location pages, JSON-LD, the Google Business Profile and directories.
7. **Build the insight register** from [assets/insight-register.md](assets/insight-register.md), at `docs/seo/insight-register.md`. Inventory the owner's first-party data, case studies, test logs and field observations, and the original photos, test videos, data charts and screenshots that show the work being done. Give each its source, method, date, sample, limits and consent, and record what failed and what was learned, so pages can tell it in the first person. Aggregate or anonymise customer data, and get written consent before naming a customer. The owner approves each entry before it's published, and `optimising-answer-passages` puts the entries on pages.
8. **Add the missing trust pages** from the templates, and link them from the site-wide footer:
   - about, and contact with a working phone number and the real address
   - privacy and cookie policies, and terms and conditions
   - editorial and corrections policies, for publishers
   - disclosures: affiliate links, sponsorship, conflicts of interest
   - shipping and returns, for shops

   Get the owner's approval before publishing the legal pages, and tell them a lawyer should review the privacy and cookie policies and the terms.
9. **Keep sourcing and dates honest.** Link every informational claim and data point, next to the claim, to a high-quality primary source: an academic paper, a government body, official statistics or the primary record. Use a review date only after a substantive review; `maintaining-content-freshness` owns the dates. Every URL redirects to HTTPS, with no mixed content.
10. **Hand off the reputation gaps.** Give the scorecard's gaps in contextual backlinks, off-site mentions, profiles and review replies to `improving-ai-citations`, with every external source that's stale or wrong. It drafts the work, and nothing is sent or posted without the owner's authorisation.
11. **Re-score and return.** Re-score each page group you changed. Return its before and after scores with the pillar scores and evidence, and each claim with its exact passage or correction, its source, and any facts still unresolved. Fix, or hand to the owner, every signal still below 2.

## Checks
- `check_page.py --facts <brand-facts.json>` (`auditing-technical-seo`) reports no brand-facts warnings on any template. Searching the source for an old hard-coded description (for example `grep -r "<old description>" src/`) finds nothing.
- Every material claim has a source a reader can inspect, or is listed as unresolved.
- Every article has a byline linking to a live author page, and every credential there links to its proof. Every YMYL page, and every page a non-expert wrote, has a dated "Fact checked by" or "Reviewed by" line.
- Each trust page exists and is linked from every page. Every key page has at least one approved entry in the insight register.
- Every signal score in the scorecard cites its evidence, and no failed must-pass goes unreported. The report calls the overall trust score internal, never Google's.

## Never
- Invent or embellish credentials, reviewers, reviews, certifications, awards, case studies or statistics. A missing fact is a question for the owner.
- Publish a credential nobody has verified, or a personal identifier without consent.
- Publish a customer's name or data without their consent.
- Show a "Fact checked by" or "Reviewed by" line, or its date, without a real review by that person behind it.
- Pass off stock or AI-generated images as evidence of first-hand work.
- Present the overall trust score as Google's, or promise rankings from it.
- Buy links, trade links at scale, pay for reviews, ask only happy customers for them, or post reviews on the business's behalf.
- Publish legal pages without the owner's approval, or send outreach without their authorisation.

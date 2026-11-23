---
name: establishing-eeat-signals
description: Builds a site's entity and E-E-A-T signals, with a brand-facts file that keeps the company description, offerings and audiences consistent on every page, author pages with verified credentials, local identifiers, a first-party insight register, trust pages and YMYL review. Use when adding authors, bios, about or trust pages, or raising credibility. Not for page copy (writing-answer-first-content).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Establishing E-E-A-T signals

Build the site-wide system that proves what the brand is and who stands behind its content. Without it, even the best-written page reads as anonymous, and engines can't be sure that every mention means the same entity. It has seven parts:
- one brand-facts file that defines the entity, which every page renders from
- named experts with verifiable credentials, on every page they touch
- explicit local identifiers
- a register of first-party insights
- trust pages
- honest sourcing
- a reputation the owner earns off-site (`earning-brand-mentions`)

## Procedure

1. **Classify the topics.** Mark each page group as YMYL or not, using [references/eeat-checklist.md](references/eeat-checklist.md). YMYL groups need a qualified reviewer and a review cycle.
2. **Define the entity in the brand-facts file.** Create it from [assets/brand-facts.json](assets/brand-facts.json), in the project's data folder (for example `src/data/brand-facts.json`).
   - Write the one canonical name and the names never to use, the category, and the one-sentence definition: "[Name] is a [category] that [does what] for [whom]."
   - Add each core offering with its one-sentence definition, its audience, who it's best for and not for, and its use cases.
   - Add the audience criteria: who the brand serves, and who it doesn't.
   - Fill in the rest (addresses, contact details, identifiers, certifications, memberships, profiles, policies, people and locations) from the repo, the live site and the owner. Ask the owner for every missing fact, and have them approve the definitions. Never invent one.
3. **Render every copy from it.** The footer shows the one-sentence definition on every page. Bios, the about and contact pages, each offering page's lead and the JSON-LD all read from the file, so the same wording repeats identically everywhere. Replace every hard-coded copy of these facts with a read from the file. Then list every public asset that restates them (profiles, directories, app stores, the press kit, slide decks) in the file's `publicAssets` register, for `earning-brand-mentions` to align.
4. **Anchor the people.**
   - Give each author a page at `/people/<slug>/`, or the project's own pattern, built from [assets/trust-page-templates.md](assets/trust-page-templates.md). It shows their role, experience, topics, external profiles and photo.
   - List each credential with its issuer, its year, and a link to the issuer's public register or directory entry that verifies it. Check each one there, or have the owner confirm it, before publishing. Show a licence or registration number only with the person's consent.
   - On every page a person wrote, add a byline with their short bio (under 50 words), linking to their author page. On reviewed pages, add "Reviewed by [name, credential] on [date]".
   - Add their Person nodes, with `hasCredential`, to each page's graph (`building-three-tier-pages`).
5. **Make the local identifiers explicit.** Show the legal name, the business registration and tax numbers, any licences and the full address in the footer or on the contact page, and give each location its own page. Keep the name, address and phone number identical everywhere: footer, contact page, location pages, JSON-LD, the Google Business Profile and directories.
6. **Build the insight register** from [assets/insight-register.md](assets/insight-register.md), at `docs/seo/insight-register.md`. Inventory the owner's first-party data, case studies, test logs and field observations, with each one's source, method, dates and consent. Aggregate or anonymise customer data, and get written consent before naming a customer. The owner approves each entry before it's published, and `writing-answer-first-content` puts the entries on pages.
7. **Add the missing trust pages** from the templates, and link them from the site-wide footer:
   - about and contact
   - privacy policy, and terms and conditions
   - editorial and corrections policies, for publishers
   - disclosures: affiliate links, sponsorship, conflicts of interest
   - shipping and returns, for shops

   Get the owner's approval before publishing the legal pages, and tell them a lawyer should review the privacy policy and terms.
8. **Keep sourcing honest, and check HTTPS.** Cite primary sources next to the claims they support. Every URL redirects to HTTPS, and no page loads mixed content. Dates and review cycles belong to `maintaining-content-freshness`.
9. **Hand the off-site work** to `earning-brand-mentions`: aligning the profiles in the register, reviews, and earned mentions.
10. **Tick off** [references/eeat-checklist.md](references/eeat-checklist.md). Fix every unticked item, or hand it to the owner.

## Checks
- `check_page.py --facts <brand-facts.json>` reports no brand-facts warnings on any template. Searching the source for an old hard-coded description (for example `grep -r "<old description>" src/`) finds nothing.
- Every article has a byline linking to a live author page, and every credential there links to its proof. Every YMYL page has a dated reviewer line.
- Each trust page exists and is linked from every page. Every key page has at least one approved entry in the insight register.

## Never
- Invent or embellish credentials, reviewers, reviews, certifications, awards, case studies or statistics. A missing fact is a question for the owner.
- Publish a credential nobody has verified, or a personal identifier without consent.
- Publish a customer's name or data without their consent.
- Show a "reviewed" date without a real review behind it.
- Buy links, trade links at scale, pay for reviews, ask only happy customers for them, or post reviews on the business's behalf.
- Publish legal pages without the owner's approval.

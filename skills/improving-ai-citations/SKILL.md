---
name: improving-ai-citations
description: Fixes what ChatGPT, Perplexity or another AI answer says about a brand, by capturing the answer and its sources, correcting it at its source on or off the site, and earning disclosed mentions on Reddit and YouTube. Use when an AI answer is wrong and you want to fix it, ignores the site or cites a competitor, or for digital PR. Not for citation rates (measuring-search-visibility).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Improving AI citations

Find out what AI answers say about the brand and where they get it, then fix each fact at its source: on the site's best page, or in the third-party sources the answers cite. AI answers draw on what others say about a brand as much as on what the brand says. Discussions, videos, reviews and articles in niche publications are among the sources they cite most, and they feed model training too. The agent researches, drafts, applies authorised edits on the site, and tracks. The owner and their staff post, send and sign in.

## Procedure

1. **Capture each answer** in a copy of [assets/citation-plan.md](assets/citation-plan.md), at `docs/seo/citation-plan.md`. For each question, whether it's the one the user raised or one of the topic map's target questions (`mapping-search-content`), record:
   - the exact question, the engine, the mode (such as AI Mode, an AI Overview or a chat), the locale and the date
   - the answer text, and every URL it links to

   Tell a brand mention apart from a link to the site. Without captures, supply the prompt panel from `measuring-search-visibility` for the owner to run, and mark the citation outcomes as unknown.
2. **Open each cited source,** and check two things separately: whether the source supports what the answer says, and whether the answer agrees with current primary evidence (the brand facts, the live page, the policy).
3. **Diagnose the gap:**
   - **Overlooked, or a competitor cited:** find the fact, use case, comparison or original result that the cited page has and the site's best page lacks.
   - **Misstated:** find the source of the wrong fact. It may be the site itself, a stale page, or a third-party listing.
   - **Visibility unexpectedly low:** verify retrieval access. Check indexing, the assistant's search crawler in robots.txt and at the CDN, and snippet controls (`auditing-technical-seo`).
4. **Fix the site.** Add the missing fact, use case, comparison or original result to the best page, with its source, scope and limits (`optimising-answer-passages`, `building-search-authority`).
5. **Fix and build the sources beyond the site.**
   - **Profiles:** align every profile in the brand facts' `publicAssets` register: the Google Business Profile, LinkedIn, Crunchbase, directories, review platforms, app stores, YouTube and Reddit, and Wikidata where the entity is notable. Write the exact text to paste, from the brand facts.
   - **Corrections:** draft a specific correction for each third-party listing or article that carries the error.
   - **Citable assets** on the site: a press page with the definition, boilerplate, fact sheet, logos, expert bios and a media contact; original data studies from the insight register; and a quote bank of statements each expert has approved.
   - **Platforms:** plan the communities, video topics, publications, podcasts and review platforms with [references/platform-playbooks.md](references/platform-playbooks.md). Give each the target questions it can answer, the person who'll take part, and a pace the owner can keep.
   - **Drafts:** write pitches, video descriptions, community answers, review requests and correction requests in `docs/seo/citations/`, from [assets/outreach-templates.md](assets/outreach-templates.md). Every draft names its author and discloses the affiliation.
6. **Hand over.** The owner or their staff publish, post, send and update profiles from their own accounts. Never post, send, sign in or accept terms on the owner's behalf unless they approve that specific action in this session.
7. **Retest after the recrawl.** Rerun comparable branded and unbranded prompts in the same engine, mode and locale. Return each claim with its cited URL, the evidence, the edit proposed or applied, and the retest result. Log new mentions and corrections in the plan.

## Checks
- Every captured answer has its question, engine, mode, locale, date, answer and links, or its outcome is marked unknown.
- Every public asset in the register matches the brand facts, or has a dated owner task to fix it.
- Every draft names its author, discloses the affiliation, and follows the platform's and the community's rules.

## Never
- Report a citation outcome nobody captured. Mark it unknown.
- Create fake accounts or sockpuppets, post as an undisclosed employee or agency, or manipulate votes, ratings or reviews.
- Buy links or mentions, pay for undisclosed placements, or trade links at scale. A paid placement carries `rel="sponsored"` and a visible disclosure.
- Reward only positive reviews, or write reviews for the business.
- Write or edit the brand's own Wikipedia article. Disclose the conflict of interest, and suggest changes on the article's talk page.
- Send bulk, untargeted outreach, or collect people's contact details by scraping.
- Post, send, sign in or accept terms on the owner's behalf without their explicit approval for that action.

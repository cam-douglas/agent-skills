---
name: earning-brand-mentions
description: Plans and drafts earned, disclosed brand mentions in the places AI answers learn from and cite (Reddit, YouTube, niche publications, podcasts, review sites, Wikidata), aligns off-site profiles with the brand facts, and tracks AI citations. Use for off-site SEO, digital PR, link building, or getting recommended by ChatGPT or Perplexity. Not for on-site trust pages (establishing-eeat-signals).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Earning brand mentions

AI answers draw on what others say about a brand as much as on what the brand says. Discussions, videos, reviews and articles in niche publications are among the sources they cite most, and they feed model training too. This skill builds that footprint by earning it: accurate profiles, assets worth citing, and genuine, disclosed participation. The agent researches, drafts and tracks; the owner and their staff post, send and sign in. The output is `docs/seo/mentions-plan.md`.

## Procedure

1. **Start the plan** from [assets/mentions-plan.md](assets/mentions-plan.md), at `docs/seo/mentions-plan.md`. Take the target questions from the topic map (`mapping-topic-clusters`), and the names, definitions and profiles from the brand facts (`establishing-eeat-signals`).
2. **Take the baseline.**
   - Run the AI citation panel (`auditing-site-seo`): for each target question, which sources the assistants cite, and how they describe the brand.
   - List the brand's current mentions, from a web search (when the session has one) for the brand, its offerings and its people, and from the owner. Note each one's platform, date, accuracy, and whether it links.
   - List the sources cited for the target questions that don't mention the brand. They're the targets.
3. **Align every profile** in the brand facts' `publicAssets` register: the Google Business Profile, LinkedIn, Crunchbase, industry directories, review platforms, app stores, marketplaces, GitHub, the YouTube and Reddit profiles, and Wikidata where the entity is notable. For each one, write the exact text to paste (name, definition, description, address, links) from the brand facts. The owner updates them, since that needs their sign-in.
4. **Build assets worth citing,** on the site:
   - a press page: the one-sentence definition and boilerplate, a fact sheet, logos, expert bios and a media contact
   - original data studies from the insight register, with their method and dates, and charts with their data
   - an expert quote bank: short statements by named experts on the target topics, each approved by its expert
5. **Plan each platform** with [references/platform-playbooks.md](references/platform-playbooks.md): which communities, which video topics, which publications and podcasts, which review platforms. Give each the target questions it can answer, the person who'll take part, and a pace the owner can keep.
6. **Draft the outreach and content** in `docs/seo/mentions/`, from [assets/outreach-templates.md](assets/outreach-templates.md): pitches built on the data, video titles, descriptions, chapters and transcripts, community answers, review requests, and requests to correct or link existing mentions. Every draft names its author and discloses the affiliation. Mark each file as a draft for the owner.
7. **Hand over.** The owner or their staff publish, post and send, from their own accounts. Never post, send, sign in or accept terms on the owner's behalf unless they approve that specific action in this session.
8. **Track** in the plan's log: each new mention (date, platform, URL, accuracy, link), each correction, and the monthly AI citation panel. When an assistant describes the brand wrongly, find the source it relies on, and ask for a correction there.

## Checks
- Every public asset in the register matches the brand facts, or has a dated owner task to fix it.
- Every draft names its author, discloses the affiliation, and follows the platform's and the community's rules.
- The plan has a dated baseline from the AI citation panel, and a monthly re-run on the owner's calendar.

## Never
- Create fake accounts or sockpuppets, post as an undisclosed employee or agency, or manipulate votes, ratings or reviews.
- Buy links or mentions, pay for undisclosed placements, or trade links at scale. A paid placement carries `rel="sponsored"` and a visible disclosure.
- Reward only positive reviews, or write reviews for the business.
- Write or edit the brand's own Wikipedia article. Disclose the conflict of interest, and suggest changes on the article's talk page.
- Send bulk, untargeted outreach, or collect people's contact details by scraping.
- Post, send, sign in or accept terms on the owner's behalf without their explicit approval for that action.

---
name: optimising-answer-passages
description: Writes and rewrites page copy for answer engines (AEO) so snippets, voice assistants and AI search engines can lift and cite it, with a self-contained lead and 50-word answers that keep their conditions. Use to write or draft a page, blog post or FAQ that answers customers' questions or should rank, or to fix a cluttered page without losing SEO content. Not for markup (validating-search-schema).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Optimising answer passages

Write each answer so that a snippet, a voice assistant or an AI answer can lift it correctly, conditions and all, and a reader gets the point in seconds. Retrieval systems split pages into passages, and favour those that answer early and make sense alone. Context and reasons (who it's for, when, and why) earn citations, and facts nobody else has earn authority.

Each page follows the three-tier architecture. All three tiers are in the HTML the server sends, and Tier 3 never states a fact the page doesn't show.

| Tier | Read by | Holds | Built with |
|---|---|---|---|
| 1. Visual UI | People first | The H1, byline, lead, summary sentences, direct answers, key facts and comparison tables. Little else: clear typography and low content density keep the page uncluttered and bounce rates down | Visible semantic HTML inside `<main>` |
| 2. Semantic overlays | People on request; crawlers on page load | The deep context: methods, evidence, edge cases, accountability, local footprint, and the change log | Labelled, keyboard-accessible `<details>` accordions, or a `<dialog>`, whose text is in the HTML at load |
| 3. JSON-LD graph | Search engines, knowledge graphs and AI systems only | The page's entities and how they relate | One `@graph`, built with `validating-search-schema` |

[assets/three-tier-template.html](assets/three-tier-template.html) shows the target markup, and [assets/example-nexus-labs.html](assets/example-nexus-labs.html) is a complete worked example of all three tiers.

## Procedure

1. **Load the inputs.**
   - the page's row in `docs/seo/topic-map.md` (`mapping-search-content`): its entity, primary query, fan-out questions and links
   - the brand facts and the insight register (`building-search-authority`)
   - the current policy, specification or primary source for every fact the page states

   Write each gap as a question for the owner. Never fill a gap with an invented number, experience, quote, reviewer or source.
2. **Choose the information gain:** at least one fact the page will hold that competing pages don't, such as first-party data, a case study, a test result or a field observation, from the insight register. If there isn't one, ask the owner for it. A page with nothing new gives an AI answer no reason to cite it.
3. **Write the brief.** Copy [assets/content-brief.md](assets/content-brief.md) to `docs/seo/briefs/<slug>.md`. Its skeleton answers the common and related questions, what the thing is, how it works, and the additional details (studies, data, references and charts).
4. **Write the lead,** the first 100 words of the main content: an H1 holding the primary query, then the entity's one-sentence definition, word for word from the brand facts, and the direct answer with its key number, date or condition. Each sentence is a dense, self-contained statement of fact. Then add three or four summary sentences. The patterns are in [references/writing-patterns.md](references/writing-patterns.md).
5. **Answer each question.** Put it in an H2 or H3, in the reader's exact words. Under it, write a plain-language answer of about 50 words whose first sentence answers on its own and names its subject. Keep the decisive conditions, units, dates and exceptions in the same passage as the claim they qualify: if a fee is credited only on approval, the fee sentence says so. Cover each intent the topic map lists: how it works, comparisons, transactional details, and the likely next question.
6. **Write the fit statements:** when the thing is best, for which audience and use cases, and when it isn't, with a comparison table against the alternatives.
7. **Format for extraction.** Use numbered steps for a process, and a table for comparable choices, with a header row, units in the headers and no merged cells. Write bullets as fragments that each hold one fact. Give every chart a data table.
8. **Lay out the tiers.**
   - Put the essential answer in Tier 1's visible semantic HTML.
   - Put optional detail in Tier 2: labelled accordions that open with the keyboard and whose text is in the HTML at load, never fetched on click. Tier 2 has four sections, written from real records only: experience (the information gain told in the first person, with its method, sample, dates and what failed, and its original photos, video, charts or screenshots), expertise, accountability, and local footprint.
   - On core pages, add the change log (`maintaining-content-freshness`). End the content with the related links from the topic map.
   - Hand Tier 3 to `validating-search-schema`.
9. **Attribute and align.** Take the byline and short bio from the brand facts, and, for YMYL topics or copy a non-expert wrote, the "Fact checked by" line from the expert's sign-off (`building-search-authority`). Use the entity's name and definition word for word. Cite primary sources next to the claims they support.
10. **Check each passage alone.** Read it out of context: it must still name its subject, state its conditions and match its source. Correct stale copy from the authoritative record, and flag any disputed fact to the owner rather than choosing a side.
11. **Apply or return** each change as its heading, the replacement copy, its placement and its source. Run the brief's self-check, then the checker on a built page:
    ```bash
    python3 .agents/skills/auditing-technical-seo/scripts/check_page.py <url-or-built-html>
    ```

## Checks
- The checker reports no lead, answer, pronoun, table or link warnings, and finds the `<details>` text in the raw HTML.
- Every answer, read alone, names its subject, states its conditions and matches its source.
- The brief names the page's information gain and where it came from. Every bracket from the patterns is filled with a sourced fact or listed as a question for the owner.
- The accordions open with the keyboard (Tab, then Enter or Space).

## Never
- Invent facts, statistics, experience, quotes, reviews or sources, or present an estimate as a measurement.
- Split a claim from its conditions, such as a price from its eligibility or a promise from its exclusions.
- Open the page or an answer with preamble, or bury the answer under an introduction.
- Stuff keywords or pad for length. One clear answer beats five restatements.
- Publish near-duplicate pages for keyword variants or towns. That's scaled content abuse.
- Hide facts in `display: none` blocks or bot-only HTML, or load accordion content on click. Google treats markup for hidden content as spam.
- Turn answers into advertising. Be objective first, with the brand as the source.
- Publish a customer's data or case study without their consent.

---
name: writing-answer-first-content
description: Writes page copy that snippets, voice assistants and AI search engines can extract and cite, with a self-contained answer in the first 100 words, 50-word answers to fan-out questions, best-for statements, tables for complex data, and first-party facts. Use to write or rewrite a page, blog post, FAQ or guide. Not for planning pages (mapping-topic-clusters) or markup (building-three-tier-pages).
metadata:
  scope: project
  detect: next.config.js next.config.mjs next.config.ts astro.config.mjs astro.config.ts nuxt.config.ts nuxt.config.js svelte.config.js gatsby-config.js gatsby-config.ts remix.config.js react-router.config.ts angular.json docusaurus.config.js docusaurus.config.ts hugo.toml hugo.yaml _config.yml eleventy.config.js .eleventy.js netlify.toml wp-config.php wp-content layout/theme.liquid index.html public/index.html src/index.html robots.txt public/robots.txt static/robots.txt app/robots.ts src/app/robots.ts package.json:react-dom
---

# Writing answer-first content

Write each page so that a search snippet, a voice assistant or an AI answer can lift a correct, attributed answer from it, and a reader gets the point in seconds. Retrieval systems split pages into passages and favour those that answer early and make sense alone. Context and reasons (who it's for, when, and why) earn citations, and facts nobody else has earn authority.

## Procedure

1. **Load the inputs.**
   - The page's row in `docs/seo/topic-map.md` (`mapping-topic-clusters`): its entity, primary query, fan-out questions and links. For a one-off page with no map, run that skill's fan-out step for this page only.
   - The brand facts and the insight register (`establishing-eeat-signals`).
   - Product and service details, numbers, case studies, test logs, credentials and sources from the repo, the CMS, the existing pages and the owner.

   Write each gap as a question for the owner. Never fill a gap with an invented number, experience, quote, reviewer or source.
2. **Choose the information gain.** Pick at least one fact for the page that competing pages don't have: first-party data, a case study, a test result or a field observation, from the insight register. If there isn't one, ask the owner for it. A page with nothing new restates what models already learned, and gives an AI answer no reason to cite it.
3. **Write the brief.** Copy [assets/content-brief.md](assets/content-brief.md) to `docs/seo/briefs/<slug>.md`. Its skeleton answers four questions:
   - the common and related questions
   - what the thing is
   - how it works
   - the additional details: studies, data, references and charts
4. **Write the lead,** the first 100 words of the main content.
   - An H1 that holds the primary query.
   - The entity's one-sentence definition, word for word from the brand facts, and the direct answer to the primary query, with its key number, date or condition. Each sentence is a dense, self-contained statement of fact.
   - Then three or four summary sentences (Tier 1), each a complete claim that still stands when quoted alone.

   The patterns are in [references/writing-patterns.md](references/writing-patterns.md).
5. **Answer each fan-out question.** Put it in an H2 or H3, in the searcher's words. Under it, give a direct answer of about 50 words. Its first sentence names the subject and answers on its own, with no "it" or "this" opener and no "as mentioned above". Cover every intent the topic map lists:
   - how it works
   - comparisons with the alternatives
   - transactional details: price, availability, how to buy or book
   - the likely next question in the conversation
6. **Write the fit statements.** Say when the thing is best, for which audience and use cases, and when it isn't. Add a comparison table against the alternatives.
7. **Format complex data for extraction.** Turn specifications, comparisons, steps and figures into:
   - tables with a header row, units in the headers, one fact per cell, and no merged cells
   - bullet fragments that start with the key term and hold one fact each
   - numbered steps, one action each
   - question-and-answer blocks

   Give every chart a data table. These structures survive conversion to markdown, which is how many AI pipelines read a page.
8. **Write Tier 2,** the deep dive behind the accordion, from real records only. It has four sections:
   - experience
   - expertise
   - accountability
   - local footprint

   Put the information gain here, with its method, sample and dates, plus the studies, standards and data that enrich the topic.
9. **Attribute and align.** Take the byline, short bio and (for YMYL topics) the reviewer line from the brand facts. Use the entity's name and definition word for word as the brand facts state them. Cite primary sources next to the claims they support.
10. **Link as the topic map says.** Link to the pillar page, to two or more siblings, and to the glossary entry for each industry term on its first use. Anchor text names the target.
11. **Run the self-check** in the brief, then the checker on a built page. If the page's template doesn't have the tiers yet, hand it to `building-three-tier-pages` for layout and markup.

## Checks
- `python3 .agents/skills/auditing-site-seo/scripts/check_page.py <url-or-built-html>` reports no lead, answer, pronoun, table or link warnings.
- The brief names the page's information gain and where it came from.
- Every bracket from the patterns is either filled with a sourced fact or listed in the brief as a question for the owner.
- The entity's name and definition match the brand-facts file word for word.

## Never
- Invent facts, statistics, experience, quotes, reviews or sources, or present an estimate as a measurement.
- Open the page or an answer with preamble, or bury the answer under an introduction.
- Stuff keywords or pad for length. One clear answer beats five restatements.
- Publish near-duplicate pages for keyword variants or towns. That's scaled content abuse. Write one strong page and link to it.
- Turn answers into advertising. Be objective first, with the brand as the source.
- Publish a customer's data or case study without their consent.

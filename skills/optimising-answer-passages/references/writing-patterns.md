# Writing patterns for answer-first content

Read this while drafting (steps 4–8). Each pattern is a frame for real facts. Where a fact is missing, leave the brackets in and add it to the brief's list of questions for the owner.

## Contents
- The lead: the first 100 words
- Summary sentences (Tier 1)
- Direct answers
- Answers by intent
- Self-contained passages
- Fit statements
- Structural formatting
- Information gain
- Evidence sentences (Tier 2)
- Language
- Worked example

## The lead: the first 100 words
Retrieval systems weight the opening of a page most, so the first 100 words of the main content must answer the primary query on their own. In this order:
1. **The H1,** holding the primary query.
2. **The definition and the answer,** in one or two sentences: "[Entity] is [category] that [does what] for [audience]. [The direct answer to the primary query, with a number, date or condition]." The definition is word for word from the brand facts.
3. **The summary sentences** below.

Every sentence is a declaration of fact that names its subject. No preamble, no question back to the reader, no "in this article".

Example, fictional, 49 words after the H1:

> **Bookkeeping for sole traders: what it costs in 2026**
>
> Ledgerly is a bookkeeping service that reconciles accounts and files quarterly tax returns for sole traders. In 2026, Ledgerly's fixed fee is $89 a month, covering up to 300 transactions, quarterly filing and one year-end review. Ledgerly's clients spend an average of 40 minutes a month on their books.

## Summary sentences (Tier 1)
Write three or four sentences under the lead. Keep entropy low: one idea per sentence, and the subject named rather than "it" or "this" ("regarding the multi-sensor layout", not "regarding this layout"), so each sentence still makes sense when it's quoted alone.
- "In summary, the core distinction is that [X] [does what] better than [Y]."
- "The primary takeaway regarding [topic] is that [claim]."
- "Specifically, [entity] differs from [alternative] because [reason]."
- "The quantitative impact of [change] resulted in [number, unit and context]."

## Direct answers
- **The heading** is the question in the searcher's own words, ending with "?".
- **The paragraph** under it answers in about 50 words (40–60):
  1. The first sentence is the answer itself, and names the subject. It has to work read aloud on its own, at about 30 words or fewer, because voice assistants read only that.
  2. The next one or two sentences qualify it: a number, a condition, an exception.
  3. If the answer has parts, a numbered list (for steps) or a table (for options) follows the paragraph, never replaces it.
- **No preamble** ("Great question", "In today's world") and no sales pitch. Be objective first. The brand appears as the source ("At [brand], we…") or as the subject, never as an advert.

Example, 54 words:

> **What is generative engine optimisation (GEO)?**
>
> Generative engine optimisation (GEO) is the practice of structuring a page's content and entity data so AI answer engines such as ChatGPT, Perplexity and Google's AI Overviews can understand, cite and summarise it. It builds on SEO's keywords with context: who the subject suits, when it's the best choice, and the evidence behind it.

## Answers by intent
The topic map lists each page's fan-out questions by intent. Answer each with the matching pattern:

| Intent | Typical questions | First sentence | Follow with |
|---|---|---|---|
| Definition | What is [X]? | "[X] is [category] that [distinguishing trait]." | Nothing, or a link to the glossary |
| How it works | How does [X] work? How do I [task]? | "[X] works by [mechanism], in [n] steps: [summary]." | A numbered list of the steps |
| Comparison | [X] vs [Y]? Is [X] better than [Y]? Alternatives to [X]? Best [X] for [need]? | "[X] suits [audience] better than [Y] because [reason]; [Y] is better when [condition]." | A comparison table with values |
| Transactional | How much does [X] cost? Where can I buy [X]? Is [X] available in [place]? How do I book? | "[X] costs [price] per [unit] as of [date], including [inclusions]." Then how to buy or book, in one sentence | A price or plan table, and the buy or book link |
| Local | [Service] near me? [Service] in [city]? | "[Business] provides [service] in [area] from [address], open [hours]." | A link to the location page |
| Problem | Why does [X] [fail]? How do I fix [X]? | "[Symptom] usually means [cause], and [fix] resolves it in [time]." | Steps, and when to call a professional |
| Follow-up | The next question people ask | A short answer that names the subject | A link to the page that covers it in depth |

## Self-contained passages
Retrieval lifts one passage, not the page, so each passage carries its own context:
- Open each section with a sentence that names its subject and answers.
- Repeat the entity's name rather than starting a passage with "it", "this" or "they". The checker flags answers that do.
- Never send the reader elsewhere for a fact the passage needs ("as mentioned above", "see below").
- Keep each section to one question. Split a section that answers two.
- State the unit, date and scope in the same sentence as the number.
- Keep each claim with its conditions. A fee credited only on approval says so in the fee sentence, and a guarantee names its exclusions in the guarantee's paragraph. A passage lifted without its conditions becomes a false answer.

## Fit statements
Say when the thing is best, for which audience and which use cases, and when it isn't:
- "[Entity] is best for [audience] who need [outcome], especially when [condition]."
- "It's not the right choice for [audience or condition]; [alternative] suits them better because [reason]."
- "Typical use cases: [1], [2], [3]."
- A comparison table of [entity] against its alternatives, on the criteria buyers actually use, with values rather than adjectives.

## Structural formatting
Put complex data into structures that stay intact when a page is converted to markdown or split into passages:
- **Tables.** A caption saying what the table compares. A header row of `<th scope="col">` cells, with units in the headers ("Price (USD per month)"). One fact per cell. No merged cells (`rowspan`, `colspan`), which break in markdown; the checker flags them. Rows are the options and columns the criteria. Never an image of a table.
- **Bullet fragments.** Start with the key term in bold, then one fact, in about 12 words or fewer, with parallel grammar: "**Battery life:** 18 hours at 50% brightness (our test, March 2026)".
- **Numbered steps.** One action per step, starting with a verb.
- **Question-and-answer blocks.** A question heading, then an answer of about 50 words.
- **Key facts.** An "At a glance" table of the three to six figures people ask about most.
- **Definitions.** "[Term] is [category] that [distinguishing trait]", linked to the glossary entry.
- **Charts.** Always next to a data table, or a sentence stating the key numbers. Crawlers can't read the image.
- **Short paragraphs.** Two to four sentences, one idea each.
- **Depth.** If a page has too much to cover, split it into a topic cluster (`mapping-search-content`).

Example comparison table, as it reads once converted to markdown:

| Plan | Price (USD per month) | Transactions included | Support |
|---|---|---|---|
| Starter | 29 | 100 | Email |
| Growth | 89 | 300 | Email and phone |

## Information gain
Each page carries at least one fact that competing pages lack, from the insight register (`building-search-authority`):
- **First-party data:** usage statistics, survey results, benchmark runs
- **Case studies:** the starting point, what was done, and the measured result, for a customer named with consent or anonymised
- **Empirical observations:** what the team saw in testing or field work
- **Original media:** photos, screenshots and diagrams from real use

State each with its method, so it can be trusted and cited:
- "In our [period] study of [sample size] [population], [finding]. Method: [one line, or a link]."
- "Across [n] [projects or customers] between [date] and [date], [metric] [changed by] [amount]."
- "When we tested [thing] under [conditions], [result] (n = [n], [date])."

## Evidence sentences (Tier 2)
Write these only from real records. Each group of evidence is one section of the deep-dive accordion.

**Experience: first-hand verification**
- "Our hands-on testing found [result]."
- "We observed a [n]% variation when [condition]."
- "Based on our internal data logs gathered across [n] [hours, runs or customers], [finding]."
- "Our primary configuration used [setup]."
- "Through our direct case study of [subject], we verified that [finding]."
- "Our first approach, [approach], failed because [reason], so we [change]."

**Expertise: how it works and where it breaks**
- "The underlying mechanism relies on [mechanism]."
- "We cross-referenced these methodologies with [a named standard or study]."
- "The technical edge cases include [cases]."
- "To resolve the structural bottleneck of [problem], we [solution]."
- "To implement this, follow these explicit phases: [1], [2], [3], [4]."

**Authority and trust: accountability**
- "Subject matter expertise contributed by [person or team, with role]."
- "Fact checked by [name, credential] on [date]."
- "Reviewed for accuracy by [name, credential] on [date]."
- "Our conflict of interest disclosure confirms [funding and affiliations, or none]."
- "Originally published by [organisation] and archived at [URL]."
- "Fully compliant with [standard], certificate [number]." Use this only for certifications the owner actually holds.

**Local footprint**, for businesses that serve a place
- "Our [services] operate within [region]."
- "Our [facility] at [address] is configured with [equipment or capability]."

## Language
- **Precise and factual:** numbers with units and dates, named standards, and named sources with links.
- **Authoritative:** write as the number-one source. Lead with the expert recommendation and its reason ("We recommend [X] for [Y] because [Z]"), backed by the evidence above.
- **Consistent:** use the entity's name and definition exactly as the brand-facts file states them. Same wording, not a paraphrase.
- **Sourced:** cite primary sources (studies, standards, official documentation) inline, next to the claim they support.

## Worked example
`assets/example-nexus-labs.html` fills every pattern above: the lead and summary sentences, answers, a fit statement, an "At a glance" table, all four evidence groups, a change log and related links. Read it when you need to see the patterns working together on one page.

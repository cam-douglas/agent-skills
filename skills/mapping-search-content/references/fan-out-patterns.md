# Query fan-out patterns

Read this at step 3. AI search engines split one question into many related sub-queries (Google calls this query fan-out), and assistants carry context from one turn of a conversation to the next. Use these patterns to predict a topic's sub-queries, then check the phrasing against real sources.

## Contents
- Intents and their patterns
- A worked fan-out
- Multi-turn chains
- Where to find the real phrasing
- Semantic topology: what to connect

## Intents and their patterns

| Intent | Patterns | Usually answered on |
|---|---|---|
| Definition | what is [X]; [X] meaning; difference between [X] and [related term] | The pillar page; the glossary |
| How it works | how does [X] work; how to [task] with [X]; [X] steps; what does [X] include | The pillar page; a how-to cluster page |
| Comparison | [X] vs [Y]; [X] or [Y] for [need]; best [category] for [audience]; alternatives to [X]; is [X] worth it | A comparison page; a "best for" page |
| Transactional | [X] price, cost or pricing; [X] near me; buy, book or hire [X]; [X] in [city]; [X] free trial; how long does [X] take | The pricing page; a location page; the offering's page |
| Problem | why does [X] [symptom]; how to fix [X]; [X] not working; [X] mistakes | A troubleshooting cluster page |
| Evaluation and trust | is [brand] legit; [brand] reviews; who owns [brand]; [brand] certifications | The about page, reviews and trust pages |
| Follow-up | what to do after [X]; how to choose a [provider]; what to ask a [provider]; [X] requirements | Cluster pages, linked from the answer before |

## A worked fan-out
Fictional topic: bookkeeping for sole traders.
- **Definition:** What does a bookkeeper do for a sole trader?
- **How it works:** How does online bookkeeping work? What records does a sole trader need to keep?
- **Comparison:** Bookkeeper or accountant for a sole trader? Is bookkeeping software enough on its own? What's the best bookkeeping service for sole traders?
- **Transactional:** How much does bookkeeping cost for a sole trader? Is there a bookkeeper near me? Can I switch bookkeepers mid-year?
- **Problem:** What happens if my books are behind at tax time?
- **Follow-up:** When does a sole trader have to register for sales tax? When should a sole trader become a company?

## Multi-turn chains
Assistants keep the context between turns. Map the likely chain for each core topic, so each turn's answer lives on a page that links to the next one:

> "What is [X]?" → "How much does it cost?" → "Is [brand] good for [audience]?" → "How do I get started?"

Each step is a question heading on some page, answered in about 50 words, with a link forward.

## Where to find the real phrasing
- **Search Console:** the site's queries, filtered to questions (who, what, how, why, which, can, does, is)
- **Search features:** Google's People Also Ask, autocomplete and related searches, and Bing's equivalents, when the session has web search
- **Assistants:** the follow-up questions ChatGPT, Perplexity, Gemini and Copilot suggest after answering the core question (the owner, or an agent with a browser tool)
- **The business:** support tickets, sales-call notes, onboarding questions and reviews
- **Communities** where the audience asks for help, such as Reddit, Quora and industry forums. Read them only
- **Competitors' FAQ and comparison pages,** to find gaps. Never copy them

## Semantic topology: what to connect
- **Operational concepts:** the methods, components and processes behind each offering, each defined once (in the glossary) and linked from where it's used.
- **Geographic locations:** each real location's page links to the services offered there, and each service page links to the locations that offer it. Content names the places, and the JSON-LD lists them in `mentions` as Place nodes.
- **Industry terms:** one glossary entry per term, with a one-sentence definition. Pages link the term on its first use, and the glossary is marked up as a DefinedTermSet.
- **Entities beyond the site:** standards, regulators and well-known tools, named consistently and linked to their authoritative source.

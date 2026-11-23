# Search landscape: SEO, GEO, AEO, AI Overviews and E-E-A-T

Read this when explaining audit findings, setting priorities or briefing content work. It holds the definitions and the ten capabilities. The procedures are in the SEO skills that own each capability.

## Contents
- The lenses
- The overall objective
- The ten capabilities
- How AI answers pick their sources
- What doesn't work
- Measuring

## The lenses

| Lens | Focus | Goal | Wins with |
|---|---|---|---|
| **SEO**, search engine optimisation | Keywords and their long-tail variants, matched to search intent | Rank in the classic results | Indexable pages, one intent per URL, titles, internal links, speed |
| **GEO**, generative engine optimisation | Context and reasons. It formats comprehensive entity data so LLMs can cite and summarise it | Be cited or summarised as a source in AI answers (ChatGPT, Perplexity, Gemini, Copilot, Claude) | High-quality, semantically rich content that adds unique value. It says when the thing is best, for which audience and for which use cases, with the information structured so AI can parse it |
| **AEO**, answer engine optimisation | Explicit answers to specific questions | Be the concise answer that needs no click, in featured snippets, People Also Ask and voice assistants (Siri, Alexa, Google Assistant) | FAQ-style sections, answer-first formatting, structured data, clear and objective answers |
| **AI Overviews and AI Mode** (Google; formerly the Search Generative Experience, SGE) | Answers synthesised from several sources and cross-checked against each other | Be one of the cited sources, even though many users stay on Google | Topical authority: context-rich pages across a subject, published and updated regularly |
| **E-E-A-T**: experience, expertise, authoritativeness and trust | The quality signals Google's raters look for | Be judged reliable, above all on YMYL topics | `establishing-eeat-signals` |

The best answer to most questions is a plain, objective one. It doesn't need the extras older search results rewarded. When the page is positioned well, that answer carries the brand's name, including when a voice assistant reads it out.

## The overall objective

Raise the chance that AI models learn from the content, reference it or recommend it, while the page still ranks. To do that, give it authority, clarity, context and fact density, so it's easy to fit into an AI answer. Write as the number-one source on the topic.

Structure matters as much as wording. How the site conceptualises and lays out its information decides two things:
- whether a direct answer can be extracted at all
- whether the context and reasoning behind the answer travel with it

So optimise for ranking, and also for how the content is curated to answer the questions people actually ask.

## The ten capabilities

The audit scores each one. Each has one owning skill.

| Group | Capability | What it means | Owner |
|---|---|---|---|
| Knowledge engine and retrieval | Entity definition alignment | One definition of the brand, its core offerings and its audiences, used word for word on every page and public profile, so every mention matches one unambiguous entity | `establishing-eeat-signals`; profiles: `earning-brand-mentions` |
| | Direct answer extraction | A dense, self-contained factual answer in the first 100 words of the page and under each question heading, so retrieval (RAG) can lift it without the rest of the page | `writing-answer-first-content` |
| | Query fan-out intent mapping | The granular sub-questions an AI search splits a query into, and the follow-ups of a multi-turn conversation: how it works, comparisons, transactional details, each answered on the right page | `mapping-topic-clusters` |
| | Structural synthesis formatting | Complex data as tables with header rows, short bullet fragments and Q&A blocks, which survive conversion to markdown and are cheap for a model to process | `writing-answer-first-content` |
| Authority, trust and context | Proprietary insight ingestion | First-party data, case studies and empirical observations that generic training data lacks, so the page adds information instead of restating it | Register: `establishing-eeat-signals`; use: `writing-answer-first-content` |
| | Semantic topology clustering | Operational concepts, locations and industry terms connected through pillar and cluster pages, a glossary and internal links, a dense web that reads as topical authority | `mapping-topic-clusters` |
| | E-E-A-T credential anchoring | Transparent author pages, verifiable clinical or professional credentials and explicit local identifiers, on the page and in the markup | `establishing-eeat-signals` |
| Crawlability and graph integration | External reference amplification | Earned, disclosed brand mentions, discussions and citations in the secondary sources AI systems learn from and cite, such as Reddit, YouTube and niche publications | `earning-brand-mentions` |
| | Raw content parsing | Content, depth and markup in the server HTML with little client-side JavaScript, so crawlers that never run scripts can parse and index it at once | `auditing-site-seo` |
| | Temporal freshness | Real updates recorded once, then shown as visible dates, `dateModified`, sitemap `lastmod` and change notes, and pushed to the engines that accept pings | `maintaining-content-freshness` |

## How AI answers pick their sources

- **Two pipelines.** Models learn what they know about a brand from training data: crawled pages, open corpora such as Common Crawl, and licensed sources. They answer live questions by retrieving pages from a search index: Google's, Bing's, or their own. Training and search use separate crawlers, so the owner can allow one without the other. Retrieval decides citations; training shapes what a model says unprompted.
- **Query fan-out.** Google's AI Mode and AI Overviews split one question into many related sub-queries and search them all. Assistants do the same across the turns of a conversation. A site whose pages answer the sub-questions (how it works, how it compares, what it costs, what to ask next) can be retrieved for several of them.
- **Passages.** Engines split each page into passages, then quote or summarise the passages that answer best. The opening of the page and of each section carry the most weight. A passage that names its subject and answers in its first sentence still works out of context. One that leans on an earlier passage ("as mentioned above", "it") loses its meaning when lifted.
- **Entities and cross-checking.** Engines resolve mentions to entities and compare claims across sources. One name and one definition everywhere, linked to the same profiles through `sameAs`, makes the brand one entity rather than several. Contradictions between the site and its profiles hurt.
- **Secondary sources.** Discussion and video platforms such as Reddit and YouTube, and niche publications, are among the sources AI answers cite most, and they feed training data too. What others say about the brand counts alongside what the brand says.
- **Google's position.** AI Overviews and AI Mode need no special markup or files. A page must be indexed and eligible to show a snippet, and the normal Search guidance applies, including the rule that structured data matches the visible content. Snippet controls (`nosnippet`, `data-nosnippet`, `max-snippet`) also limit what AI features can quote.
- **Freshness and authority.** Regularly updated, well-sourced pages from sites with topical depth are cited more than one-off pages. Live-search answers to time-sensitive questions favour pages with clear, recent dates.

## What doesn't work

These are against Google's spam policies, or simply don't help:
- hidden or bot-only text, and serving crawlers different content from users (cloaking)
- link schemes: bought links, or links exchanged at scale
- doorway pages and near-duplicates for every keyword or town
- mass-produced pages with no added value (scaled content abuse)
- keyword stuffing, and the meta keywords tag
- structured data for things the page doesn't show
- changing dates without changing the content
- fake accounts, undisclosed staff posts and paid reviews on other platforms

## Measuring

- **Google Search Console:** clicks, impressions and queries. AI Overviews and AI Mode are counted inside web search, not reported separately. Question-shaped queries show which question to answer next.
- **Bing Webmaster Tools:** the same for Bing, which also feeds Copilot.
- **Analytics:** referrals from chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai.
- **The AI citation panel:** a fixed list of 10–20 target questions from the topic map, asked every month in the same assistants (ChatGPT, Perplexity, Gemini or AI Mode, Copilot and Claude), in fresh sessions with no history. For each answer, record:
  - whether the site is cited, and which URL
  - whether the brand is described as its definition says
  - which other sources are cited (they're targets for `earning-brand-mentions`)

  The owner runs it, or an agent with a browser tool. The audit plan's measurement section holds the table.

# E-E-A-T scoring

Read this at step 1 to classify and score each page group, and at step 11 to re-score it. It defines the four pillars, the signals that show each one, and this pack's internal measure, the overall trust score, which shows where a page's trust is weakest and what to fix first.

## Contents
- What E-E-A-T is, and what the score is for
- The four pillars
- YMYL topics
- Who, how and why
- Signals
- Must-passes
- Calculating the score
- Worked example

## What E-E-A-T is, and what the score is for

Google uses E-E-A-T (experience, expertise, authoritativeness and trustworthiness) to describe reliable, helpful content. It's a holistic evaluation framework, not a direct ranking factor or a score. Google's systems use many signals that align with it, its quality raters apply it when they evaluate results, and AI answer engines cross-check similar signals when they choose what to cite.

The overall trust score below is this pack's internal measure, for finding the weakest pillar and tracking progress. Google computes nothing like it. Never present it as Google's score or promise rankings from it, and read it with its evidence: the number never replaces judging whether the page deserves trust.

## The four pillars

Trust is the centre. Google's rater guidelines call it the most important member of the family: experience, expertise and authoritativeness all serve it, and an untrustworthy page has low E-E-A-T however experienced, expert or authoritative it seems. Without trust, the other three are irrelevant. With it, a page earns a high overall trust score only when all three of the others rank highly too, because one strong pillar can't make up for a weak one.

| Pillar | The question it asks | Evidence on the site |
|---|---|---|
| **Experience** (first-hand knowledge) | Does the page show the first-hand, lived or hands-on experience the topic needs, from someone with a wealth of it? | Original photos, test videos, data charts and screenshots of the work; a first-person account of the method, what failed and what was learned; dated case studies and results |
| **Expertise** (formal knowledge) | Do we have the knowledge, skills, education or professional credentials the topic needs? If not, who does, and could review the page or be quoted on specific points? | Complete author bios with degrees, certifications, awards and past work; a "Fact checked by" line from a credentialed professional; named experts quoted on the points they're qualified to make |
| **Authoritativeness** (reputation) | How is the site a definitive, reliable, go-to source on the topic that its peers recognise, and if it isn't, how could it become one? | Contextual links and citations from sites the niche already trusts; digital PR, interviews, forum and community discussions that tie the brand to the topic; consistent profiles; resources that peers cite |
| **Trustworthiness** (accuracy and safety) | Is the page safe, honest, factually correct and transparent? | HTTPS; cookie and privacy policies; about and contact pages with a real address and a working phone number; legal identifiers; claims verified and cited to primary sources; disclosures; honest replies on review platforms |

Google also stresses:
- original, well-researched content
- citing authoritative sources
- updating content regularly

## YMYL topics

Your Money or Your Life (YMYL) topics can significantly affect someone's health, finances, safety or happiness, such as health, finance and law. Google also counts civic and societal topics. It holds these pages to its highest standard of trust, so the score squares their trust factor (see "Calculating the score").

On a YMYL page:
- **Author or reviewer:** someone qualified, named with the credential that qualifies them, verifiable through the issuer's register.
- **Fact-check line:** a visible "Fact checked by [name, credential] on [date]" or "Reviewed by [name, credential] on [date]", renewed on a cycle (for example every 6 to 12 months).
- **Sources:** every claim is cited to a primary source, such as clinical guidelines, peer-reviewed studies, regulators or official statistics.
- **Limits:** no advice beyond the author's qualification. Where it's needed, refer readers to a professional.
- **Disclosures:** conflicts of interest, sponsorship and affiliate links are disclosed next to the content they affect.

## Who, how and why
Google asks three questions of each page:
- **Who** created it? Show a byline that links to an author page wherever readers would expect one.
- **How** was it created? Describe the method, such as how products were tested or how data was gathered. Disclose any use of AI or automation where readers would reasonably wonder about it.
- **Why** does it exist? It should exist to help readers. A page made mainly to attract search traffic fails this test.

## Signals

Score each signal 0 (missing, or no evidence), 1 (partial) or 2 (done), and record its evidence: a URL, a file, a register entry or the owner's confirmation. Score site signals once for the whole site, and page signals for each page group (a template or topic cluster) and each key page. Leave a signal that can't apply, such as cited sources on a page that makes no claims, out of both the points and the points possible, and say why. Missing evidence scores 0; it never makes a signal not apply.

**Experience: first-hand knowledge**

| Signal | Scope | Done (2) when |
|---|---|---|
| E1 Multimedia proof | Page | The page embeds original photos, test videos, data charts or screenshots that show the item tested or the workflow carried out, each from an approved insight-register entry. Stock and AI-generated images never count |
| E2 First-person method | Page | In "I" or "we", the page says how the work was done, what failed and what was learned, not only the result |
| E3 Dated, scoped results | Page | Each case study, result or dataset gives its date, sample, duration and conditions, from an approved register entry |
| E4 Depth of experience | Page | The byline or author page states the author's hands-on track record in the topic (years, projects or cases), matching the brand facts |

**Expertise: formal knowledge**

| Signal | Scope | Done (2) when |
|---|---|---|
| X1 Complete author bio | Page | The byline links to an author page that shows the qualifications the topic needs: degrees, certifications, industry awards and past professional work. Each credential gives its issuer and year and links to the register entry that verifies it, and Person markup carries `hasCredential` for each |
| X2 Expert sign-off | Page | A qualified author wrote the page, or a credentialed professional reviewed and signed off what a non-expert, such as a copywriter, wrote. The page shows "Fact checked by [name, credential] on [date]", linked to their author page, and YMYL pages always show it |
| X3 Gaps covered by named experts | Page | No claim goes beyond the qualifications the page shows. Where the team lacks one, a named, qualified expert is quoted or cited on that specific point, with their consent |

**Authoritativeness: reputation**

| Signal | Scope | Done (2) when |
|---|---|---|
| A1 Contextual backlinks | Page | Established sites the niche already recognises link to or cite these pages editorially, in relevant context, as the Search Console Links report or a backlink tool shows. Bought or traded links never count |
| A2 Off-site mentions | Page | Digital PR, media interviews, industry forums and community discussions name the brand in connection with this topic, as recorded in the citation plan (`improving-ai-citations`) |
| A3 Consistent profiles | Site | Every entry in the `publicAssets` register (the Google Business Profile, LinkedIn, industry directories, and Wikidata if the entity is notable) uses the brand-facts name, definition, address and links |
| A4 Go-to resources | Page | The site covers the topic's whole cluster (`mapping-search-content`), and holds resources that peers cite, such as original research, datasets, tools or guides |

**Trustworthiness: accuracy and safety**

| Signal | Scope | Done (2) when |
|---|---|---|
| T1 Secure | Site | Every URL redirects to HTTPS, with a valid certificate and no mixed content |
| T2 Transparent | Site | About and contact pages are linked from every page. The about page says who runs the site, its history, what it offers and for whom, and the team. The contact page gives an email, a working phone number and the physical address (or the service area, where there are no premises customers visit). Cookie and privacy policies and the terms are linked from every page, and shops also link shipping and returns. The legal name, registration and tax numbers and any licences appear, and `check_page.py --facts` reports no brand-facts warnings |
| T3 Cited sources | Page | Every informational claim and data point links, next to the claim, to a high-quality primary source: an academic paper, a government body, official statistics or the primary record |
| T4 Accurate | Page | Every material claim was checked against its primary record, and no known error remains. The page shows when it was published and last substantively updated (`maintaining-content-freshness`). Publishers have editorial and corrections policies, marked up as `publishingPrinciples` and `correctionsPolicy` |
| T5 Honest | Page | Affiliate links, sponsorship, conflicts of interest and any use of AI are disclosed next to what they affect, and nothing deceives: no fake reviews, invented credentials, or ads made to look like content |
| T6 External sentiment | Site | Every review platform the business is listed on (the Google Business Profile, Trustpilot, the Better Business Bureau or the sector's own) shows recent, factual replies from the business, negative reviews included, and every customer is invited to review, not only happy ones (`improving-ai-citations`). Record each platform's rating, review count and reply rate |

## Must-passes

A failed must-pass sets the trust factor to 0, so the overall trust score is 0 until it's fixed, however strong the other pillars are.

| Must-pass | Fails when | Signal |
|---|---|---|
| Secure | Any page loads over HTTP, or with mixed content | T1 |
| Identifiable | Readers can't tell who runs the site, or how to reach them | T2 |
| Accurate | The page makes a material claim known to be false | T4 |
| Honest | A paid relationship or conflict of interest is undisclosed, or anything deceives | T5 |
| Qualified, on YMYL pages | No qualified author or reviewer is named, with a verifiable credential and a date | X2 |
| Sourced, on YMYL pages | A material claim has no primary source | T3 |

## Calculating the score

1. **Pillar scores.** Add each pillar's signal scores, site and page, divide by the points possible, and multiply by 100.
2. **Supporting score** = (the average of Experience, Expertise and Authoritativeness + the lowest of the three) ÷ 2. The weakest pillar counts twice, so a balanced page outscores a lopsided one with the same points.
3. **Trust factor** = Trustworthiness ÷ 100, squared on YMYL pages. A failed must-pass makes it 0.
4. **Overall trust score** = supporting score × trust factor. Round only this final number, to a whole number.

| Overall trust score | Band |
|---|---|
| 0, with a failed must-pass | Fails trust |
| Under 50 | Weak |
| 50 to 79 | Developing |
| 80 to 100 | Strong, the target for every key page and every YMYL page |

Fix in this order: failed must-passes, then the other trust signals, then the lowest of the other three pillars, then the rest. Trust multiplies everything else, so its gaps usually cost the most. Re-score after each round of fixes.

## Worked example

A group of personal-finance guides, which is YMYL, with no failed must-pass:
- **Pillar scores:** Experience 4 of 8 points = 50; Expertise 6 of 6 = 100; Authoritativeness 4 of 8 = 50; Trustworthiness 9 of 12 = 75 (no cookie policy, a few minor figures without sources, and no replies to reviews)
- **Supporting score** = ((50 + 100 + 50) ÷ 3 + 50) ÷ 2 = (66.7 + 50) ÷ 2 = 58.3
- **Trust factor** = 0.75² = 0.5625
- **Overall trust score** = 58.3 × 0.5625 = 33, Weak. The same guides on a topic that isn't YMYL would score 58.3 × 0.75 = 44.

Closing the three trust gaps lifts the score to 58 (Developing), more than raising both experience and authoritativeness to 100 would (56). Experience and authoritativeness, tied for lowest, come next.

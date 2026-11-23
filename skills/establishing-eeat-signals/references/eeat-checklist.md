# E-E-A-T checklist

Read this at step 1 to classify topics, and at step 10 to verify. Google uses E-E-A-T to describe reliable, helpful content. Its systems don't score E-E-A-T directly; they use many signals that align with it, and its quality raters apply it when they evaluate results, hardest on Your Money or Your Life (YMYL) topics. AI answer engines cross-check the same signals when they choose what to cite.

## Contents
- The four signals
- YMYL topics
- Who, how and why
- Checks by signal

## The four signals

| Signal | What it means | Evidence on the site |
|---|---|---|
| **Experience** | The creator's first-hand knowledge of the topic | Case studies, real-world applications, original photos, test logs, dated results, from the insight register |
| **Expertise** | A high level of knowledge and skill in the field | Author bios, employee profiles, qualifications and credentials that can be verified, sign-off by a reviewer |
| **Authoritativeness** | The site's reputation as a reliable source | Mentions and backlinks from authoritative sites; ratings on platforms such as the Better Business Bureau or Yelp; overall reputation |
| **Trustworthiness** | How credible the site is, and how it presents information | Contact information, a physical address, official identifiers, a secure (HTTPS) site, clear terms and conditions, a privacy policy |

Trust matters most. Google's rater guidelines say that experience, expertise and authority all serve trust, and that an untrustworthy page has low E-E-A-T however expert it looks.

Google also stresses:
- original, well-researched content
- citing authoritative sources
- updating content regularly

## YMYL topics
YMYL topics can significantly affect someone's health, finances, safety or happiness. Google also counts civic and societal topics.

On a YMYL page:
- **Author or reviewer:** someone qualified, named with the credential that qualifies them, verifiable through the issuer's register.
- **Reviewer line:** a visible "Reviewed by [name, credential] on [date]", renewed on a cycle (for example every 6 to 12 months).
- **Sources:** every claim is cited to a primary source, such as clinical guidelines, peer-reviewed studies, regulators or official statistics.
- **Limits:** no advice beyond the author's qualification. Where it's needed, refer readers to a professional.
- **Disclosures:** conflicts of interest, sponsorship and affiliate links are disclosed next to the content they affect.

## Who, how and why
Google asks three questions of each page:
- **Who** created it? Show a byline that links to an author page wherever readers would expect one.
- **How** was it created? Describe the method, such as how products were tested or how data was gathered. Disclose any use of AI or automation where readers would reasonably wonder about it.
- **Why** does it exist? It should exist to help readers. A page made mainly to attract search traffic fails this test.

## Checks by signal

**Entity definition**
- [ ] The brand-facts file holds one canonical name, the category, the one-sentence definition, each core offering with its definition and audience, and the audience criteria, approved by the owner
- [ ] The footer shows the definition word for word on every page, and `check_page.py --facts` reports no brand-facts warnings

**Experience**
- [ ] Each key page shows first-hand evidence from the insight register: a case study, original data, photos or screenshots from real use, or a described test method
- [ ] Results are dated and scoped (sample size, duration, conditions)
- [ ] Every register entry records its source, method, dates and consent, and the owner's approval

**Expertise**
- [ ] Every article has a byline that links to an author page
- [ ] Each author page gives the person's role, experience, topics and external profiles, plus each credential with its issuer, its year and a link to the register entry that verifies it
- [ ] Person markup carries `hasCredential` for the credentials the author page shows
- [ ] Each YMYL page has a reviewer line with a credential and a date

**Authoritativeness**
- [ ] Every public asset in the `publicAssets` register (Google Business Profile, LinkedIn, industry directories, Wikidata if the entity is notable) uses the brand-facts name, definition, address and links (`earning-brand-mentions`)
- [ ] The owner has an approved plan for earning mentions: expert commentary, original research that others cite, partnerships, genuine reviews (`earning-brand-mentions`)

**Trustworthiness**
- [ ] The legal name, business registration and tax numbers, and any licences appear in the footer or on the contact page, matching the JSON-LD
- [ ] A contact page gives an email, a phone number and a physical address (or service area) that match the brand facts and the Google Business Profile
- [ ] An about page says who runs the site, its history, what it offers and for whom, the team and their credentials
- [ ] A privacy policy and terms and conditions are linked from every page. Shops also link shipping and returns
- [ ] Publishers have an editorial policy and a corrections policy, marked up as `publishingPrinciples` and `correctionsPolicy`
- [ ] Affiliate links, sponsorship and conflicts of interest are disclosed
- [ ] Every URL uses HTTPS, with no mixed content
- [ ] Every page shows when it was published and when it was last substantively updated (`maintaining-content-freshness`)

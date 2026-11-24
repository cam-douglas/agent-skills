# Trust page templates

Starting points for the pages and lines that `building-search-authority` adds. Fill them from the brand-facts file and the owner. The owner approves the legal pages, and a lawyer should review the privacy policy and terms.

## Byline and short bio
> By [Name], [job title] · Updated [date]
>
> [Name] is a [role] at [organisation] with [years of experience or qualification]. [One sentence of first-hand experience relevant to this page.]

Keep it under 50 words. The same text appears on every page (`shortBio` in the brand facts). The name links to the author page.

## Fact-check line, for YMYL pages and pages a non-expert wrote
> Fact checked by [Name], [credential], on [date].

Write "Reviewed by" instead when the expert reviewed the whole page, not only its facts. The name links to their author page. Show the line only after that person has checked the page.

## Author page
1. Name, photo, role and organisation
2. Formal qualifications (degrees, certifications and licences), each with its proof:
   > [Credential], [issuing body], [year]. [Verify on the [register name]](https://[register entry URL]).

   Show a registration or licence number only with the person's consent.
3. Industry awards, each with the awarding body, its year and a link to the announcement
4. Past professional work: earlier roles, employers and notable projects
5. Hands-on experience: years in the field, and first-hand involvement in the topics they cover
6. The topics they write about or review
7. External profiles: LinkedIn, ORCID, Google Scholar, professional registers
8. Their articles, listed automatically

Markup: a ProfilePage whose `mainEntity` is the Person, with `hasCredential` for each credential shown (`validating-search-schema`).

## About page
- What the organisation is, in the one-sentence definition, word for word
- Its core offerings, each with its one-sentence definition and who it's for, linking to the offering's page
- Who it serves, and who it doesn't
- Who runs the organisation, and since when
- The team, with links to their author pages
- Credentials, certifications, memberships and awards: only real ones, each linked to its proof
- How to get in touch, linking to the contact page

## Contact page
- Email, a phone number that's answered, the physical address customers can visit (or the service area, where there are no such premises), and opening hours, identical to the brand facts and the Google Business Profile
- The legal name, and the business registration and tax numbers, each linked to the official register entry where one exists
- A form if wanted, as well as these details, never instead of them
- A map or directions, for physical locations

## Site footer
> [The one-sentence definition, word for word]
>
> [Legal name] · [registration number] · [street address, locality] · [phone] · [About] · [Contact] · [Privacy] · [Cookies] · [Terms]

## Editorial policy, for publishers
- Who writes and reviews the content, and what qualifies them
- How topics are researched and sources chosen (primary sources first)
- Whether AI or automation is used, and how people check its output
- The review cycle, and how updates are dated
- Independence: how advertising and affiliate income are kept apart from editorial decisions

## Corrections policy
- How readers report an error, with an address or form
- How quickly errors are corrected, and how corrections are shown: a dated note on the page

## Disclosures
> [Organisation] may earn a commission when you buy through links on this page. This doesn't change our recommendations, which follow [link to the method].
>
> This research was [funded by / independent of] [funder]. [Authors] have [no / the following] conflicts of interest: [list].

Place a disclosure before the first affiliate link, or next to the claim it qualifies. Not only in the footer.

## Privacy policy, cookie policy and terms
These are outlines only. The owner, ideally with a lawyer, writes the final text.
- **Privacy policy:** what data is collected and why, the legal basis, who it's shared with, how long it's kept, users' rights, and who to contact.
- **Cookie policy:** each cookie or similar tracker the site sets, what it's for, how long it lasts, and how to refuse it or withdraw consent. It can be a section of the privacy policy.
- **Terms:** who may use the site, purchases and refunds (for shops), liability, and the governing law.

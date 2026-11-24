# Structured data for three-tier pages

Read this when you build Tier 3 (step 4), and whenever the checker reports JSON-LD problems.

## Contents
- Rules
- Site-wide nodes and their @ids
- Nodes by page type
- Entities, offerings, credentials and topics
- Where each property belongs
- Google features and their limits
- Serialising it in a framework
- Validating

## Rules
1. **One graph per page.** Use a single `<script type="application/ld+json">` with an `@graph` array. Each node gets an absolute, unique `@id`, and nodes refer to each other with `{"@id": "…"}`.
2. **Define every node you refer to.** Google doesn't fetch an `@id` from another page. Render the Organization, WebSite and Person nodes into every page's graph from the brand-facts file.
3. **Mark up only what the page shows.** Every fact about the page's own content (the article and its claims, products, reviews, questions, places) must appear in Tier 1, Tier 2 or the page chrome (byline, breadcrumb, footer). The site's organisation and people may also carry identifying facts (logo, profiles, job title, credentials, memberships) that their own about or author page shows, when this page links there. Google treats markup for content people can't see as spam, and can take manual action against it. Tier 3 adds structure, never new facts.
4. **Put properties on the types that define them.** The checker flags the common misplacements below; the Schema Markup Validator catches the rest.
5. **Use specific URLs.** `logo` and `image` take an image URL. `sameAs` takes the exact profile or article URL: a Wikidata item, a Wikipedia article, the company's LinkedIn page. Never a bare domain.
6. **Write dates in ISO 8601 with a time zone,** from the page's single date source (`maintaining-content-freshness`). `dateModified` changes only when the content does, and matches the visible "Updated" date and the sitemap's `lastmod`.
7. **Generate the graph** from the brand facts and the page's own fields, in the template. Don't hand-write it page by page.

## Site-wide nodes and their @ids

| Node | @id | On which pages | From |
|---|---|---|---|
| Organization | `https://example.com/#organization` | Every page | Brand facts |
| WebSite | `https://example.com/#website` | Every page | Brand facts |
| Person | `https://example.com/people/<slug>/#person` | Their author page, and every page they wrote or reviewed | Brand facts `people` |
| Service or Product, one per core offering | `https://example.com/<offering path>/#service` (or `#product`) | Its own page, and pages that compare or sell it | Brand facts `offerings` |
| LocalBusiness, or a subtype such as `Dentist` or `ProfessionalService` | `https://example.com/locations/<slug>/#localbusiness` | Its location page, plus the home or contact page | Brand facts `locations` |
| DefinedTermSet, the glossary | `https://example.com/glossary/#terms` | The glossary page | The topic map's glossary |
| WebPage, or a subtype | `<page URL>#webpage` | Its own page | The page |
| Article, `BlogPosting` or `TechArticle` | `<page URL>#article` | Its own page | The page |
| BreadcrumbList | `<page URL>#breadcrumb` | Its own page | The route |

Keep @ids stable forever. They're the entity's identity across every page.

## Nodes by page type

| Page | Nodes, besides Organization and WebSite |
|---|---|
| Home | WebPage; LocalBusiness if there's a single location |
| Article, guide or research | WebPage (with `reviewedBy` and `lastReviewed`), an Article type with `about`, `mentions` and `citation`, Person for the author and the reviewer, BreadcrumbList |
| Pillar or hub page | CollectionPage as the WebPage node, with `hasPart` listing the cluster pages; an Article type if it's a guide |
| Service or product page | Service (or Product) with `provider`, `audience`, `areaServed` and `offers` |
| Review of a product or service | Also Product (or Service), and a Review with `positiveNotes` and `negativeNotes` |
| FAQ page | FAQPage as the WebPage node, with `mainEntity` listing Question nodes, each with an `acceptedAnswer` |
| Location or contact page | LocalBusiness with `address`, `geo`, `telephone` and `openingHoursSpecification` |
| Author page | ProfilePage as the WebPage node, with `mainEntity` set to the Person and their credentials |
| Glossary | DefinedTermSet with `hasDefinedTerm`, one DefinedTerm per entry |
| Research with original data | Dataset, with `variableMeasured`, `temporalCoverage`, `license` and a `distribution` |

## Entities, offerings, credentials and topics

**Topics (semantic topology).** On each article, `about` names the main topic and `mentions` names the other entities the page discusses: concepts, places, standards, products. Each is a Thing with `name` and a `sameAs` to its Wikidata item or Wikipedia article, so engines link the page into the entities they already know. Use the same `sameAs` for the same concept on every page.

```json
"about": [{"@type": "Thing", "name": "Edge computing", "sameAs": "https://en.wikipedia.org/wiki/Edge_computing"}],
"mentions": [{"@type": "Place", "name": "Melbourne", "sameAs": "https://www.wikidata.org/wiki/Q3141"}]
```

**Offerings and audiences (entity definition).** Each core offering is a Service or Product node whose `description` is its one-sentence definition, word for word from the brand facts. `audience` belongs on the offering, not the Organization:

```json
{"@type": "Service", "@id": "https://example.com/bookkeeping/#service", "name": "Bookkeeping for sole traders",
 "description": "[The offering's one-sentence definition]", "provider": {"@id": "https://example.com/#organization"},
 "serviceType": "Bookkeeping", "areaServed": {"@type": "Country", "name": "Australia"},
 "audience": {"@type": "BusinessAudience", "audienceType": "Sole traders"},
 "offers": {"@type": "Offer", "price": "89.00", "priceCurrency": "AUD", "validFrom": "2026-01-01"}}
```

**Credentials (credential anchoring).** On a Person, `hasCredential` holds each qualification, licence or registration the author page shows. `url` points at the issuer's public register entry that verifies it. `identifier` holds a registration number only when the person agreed to show it:

```json
"hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "[Credential]",
  "credentialCategory": "[degree, licence or certification]",
  "recognizedBy": {"@type": "Organization", "name": "[Issuing body]"}, "url": "[Public register entry]"}],
"identifier": {"@type": "PropertyValue", "propertyID": "[Register name]", "value": "[Registration number]"},
"memberOf": {"@type": "Organization", "name": "[Professional body]"},
"knowsAbout": ["[Topic]"], "sameAs": ["[ORCID, LinkedIn or register URL]"]
```

**Local identifiers.** On the Organization, use the matching property for each official identifier the footer or contact page shows: `taxID`, `vatID`, `leiCode`, `duns`, or `identifier` with a PropertyValue for a company or business registration number. On each LocalBusiness, the `name`, `address`, `telephone` and `geo` match the Google Business Profile exactly.

**Glossary terms.** Each DefinedTerm has `name`, `description` (its one-sentence definition), `url` (its anchor on the glossary page) and `inDefinedTermSet`.

## Where each property belongs
Each of these is commonly put on the wrong type:

| Property | schema.org defines it on | Use it like this |
|---|---|---|
| `reviewedBy`, `lastReviewed`, `significantLink` | WebPage and its subtypes | Put review details on the WebPage node, not the Article |
| References to authoritative sources | (none needed) | Use `citation` on the Article: CreativeWork nodes with `name` and `url` |
| `positiveNotes`, `negativeNotes` | Review and Product | Put pros and cons on a Review of the item. Google reads them only as an ItemList of ListItem, each with `position` and `name` |
| `reviewAspect` | Review, Rating and Guide | Put it on the Review node |
| `hasMeasurement` | Product, Offer, Certification and SizeSpecification | A measured value of the reviewed item, as a QuantitativeValue with `value`, `unitText`, `minValue` and `maxValue` |
| `competencyRequired` | LearningResource and EducationalOccupationalCredential | On a TechArticle, use `proficiencyLevel` (`Beginner` or `Expert`) and `dependencies` instead |
| `isoCode` | Not a schema.org property | Use `hasCertification` with a Certification node (`name`, `issuedBy`, `certificationIdentification`) |
| `audience` | CreativeWork, Product, Service and Event | Put an offering's audience on its Service or Product node, never on the Organization |
| `hasCredential` | Person and Organization | Each credential as an EducationalOccupationalCredential |
| `logo` | Organization | An image URL or an ImageObject, never the home page URL |
| `areaServed` for a country | Organization, Service and others | `{"@type": "Country", "name": "…"}` |

## Google features and their limits
- **Article:** give `headline`, `image`, `datePublished`, `dateModified`, and an `author` with `name` and `url`. For `image`, supply 16:9, 4:3 and 1:1 versions, each at least 50,000 pixels (width × height).
- **Organization:** give `name`, `url`, `logo` (at least 112 × 112 pixels), `sameAs` and contact details, on the home or about page.
- **LocalBusiness:** `name` and `address` are required. Also give `geo` (at least five decimal places), `telephone`, `openingHoursSpecification` and `url`. Match the Google Business Profile exactly.
- **Review snippets, pros and cons:** only on editorial reviews of products, never on a merchant's own product pages. The pros and cons must be visible on the page.
- **FAQPage and HowTo:** FAQPage is valid schema.org, and other engines can use it. But since 2023, Google has shown FAQ rich results only for well-known government and health sites, and it has retired HowTo rich results. Use them only where the questions or steps are visible on the page, and expect no rich result from Google.
- **Dataset:** Google Dataset Search reads Dataset markup. Give `name`, `description`, `license`, `creator` and a `distribution`.
- **Breadcrumbs:** a BreadcrumbList that matches the visible breadcrumb.
- **No guarantees:** valid markup makes a page eligible for a rich result. It never guarantees one.

## Serialising it in a framework
Build the graph as an object, serialise it with `JSON.stringify(graph)`, and replace every `<` with `\u003c`, so that no value can close the script tag early. Then render it on the server:
- **Next.js (App Router):** in the page's server component, `<script type="application/ld+json" dangerouslySetInnerHTML={{ __html: json }} />`.
- **Astro:** `<script type="application/ld+json" set:html={json} />`.
- **Nuxt:** `useHead({ script: [{ type: "application/ld+json", innerHTML: json }] })`.
- **WordPress:** extend the SEO plugin's own graph (Yoast or Rank Math) through its filters. Don't add a second graph alongside it.
- **Static HTML:** generate the JSON at build time and inline it.

## Validating
1. Run `python3 .agents/skills/auditing-technical-seo/scripts/check_page.py <url-or-built-html> --facts <brand-facts.json>` from the repo root.
2. Run Google's Rich Results Test (https://search.google.com/test/rich-results) for Google's features.
3. Run the Schema Markup Validator (https://validator.schema.org/) for schema.org validity.
4. After deploying, check the enhancement reports in Search Console, which show errors across the whole site.

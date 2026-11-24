# Vertical checks

Read this at step 2. Each surface lists what must match across its records, and how to check it. Only the owner can change their profiles and feeds; draft those changes for them.

## Contents
- Local results and Maps
- Shopping
- Language and region variants
- Images
- Video
- News

## Local results and Maps
- **The profile.** The Google Business Profile is verified, and its primary category names the main service. The business name is the real-world name, with no added keywords; Google's guidelines forbid them.
- **Branch or service area.** A storefront or staffed office shows its address. A service-area business hides its address and lists the areas it serves. Never invent an address to appear in a town.
- **The facts.** Hours (including holiday hours), phone number, website link and booking or appointment links are current and work. For several locations, each profile links to its own location page, not the home page.
- **The location page** shows the same name, address, phone and hours in its text, with directions, the local team or facts, and the services offered there. Its LocalBusiness markup (or a subtype) carries the `address`, `geo` (five decimal places), `telephone`, `openingHoursSpecification` and `url`.
- **Other maps.** Bing Places and Apple Business Connect (Apple Maps) carry the same facts.
- **Check:** search the business name and town, confirm the profile shows the right hours, phone and website, then follow the booking link through to a booking.

## Shopping
- **The feed matches the landing page,** for every variant: `id`, `title`, `description`, `link` (the variant's own URL), `image_link`, `price` with its currency, `sale_price` with its dates, `availability` and `condition`, plus the identifiers `gtin`, `mpn` and `brand` where they exist. Variants of one product share an `item_group_id`.
- **Each variant has a URL that preselects it,** through a parameter or its own path, so the page shows the feed's price and availability for that variant.
- **Shipping and returns** match the returns and shipping pages, whether they're set in Merchant Center or in the markup (`shippingDetails`, and `hasMerchantReturnPolicy` with a MerchantReturnPolicy node).
- **The page's markup** is a Product (or a ProductGroup with `hasVariant`), with `offers` giving the `price` as a number, the `priceCurrency` as an ISO 4217 code, the `availability` and the `url`, plus `gtin` or `mpn` and `brand`.
- **Markets.** Each target country gets its own feed or country settings, with the local currency and language. Prices follow each market's rules on including tax, and the tax and shipping settings in Merchant Center match.
- **Check:** for three products and each of their variants, compare the feed row, the rendered page and the JSON-LD, then read Merchant Center's diagnostics for disapprovals.

## Language and region variants
- **One URL per language or region version.** Never swap the content on one URL by cookie or IP address.
- **hreflang.** Each version lists every version, itself included, with a language code (ISO 639-1) and an optional region code (ISO 3166-1 alpha-2), such as `en-AU`, `en-GB` or `de`, plus `x-default` for the fallback or chooser page. The links are reciprocal: if A lists B, B lists A. Use one method: `<link rel="alternate" hreflang="…">` in the head, HTTP headers, or the sitemap.
- **Canonicals** point to the page's own version, never across languages. Every hreflang target returns 200 and is canonical and indexable.
- **Language.** `<html lang>` matches the version, and the content is translated, not only the navigation.
- **Currency.** A region's version shows the local currency, and checkout keeps it.
- **Choice.** The language switcher uses plain links. Visitors can always choose another version; at most, suggest one with a banner.
- **Check:** for each version, confirm the self-referencing canonical, a complete and reciprocal hreflang set, the `lang` attribute and the currency.

## Images
- Content images are `<img>` or `<picture>` elements with a `src`, not CSS backgrounds, so they can be indexed.
- Alt text describes the image in its context, and file names are descriptive.
- Images sit near the text they illustrate, and any text inside an image also appears in the HTML.
- Responsive `srcset` and `loading="lazy"` are fine, as long as the `<img>` is in the HTML the server sends.
- robots.txt doesn't block image paths that should appear in image search. An image sitemap helps only for images crawlers can't find.

## Video
- **A watch page** for each important video, where the video is the main content, with its title, description and transcript on the page. Google indexes videos mainly from such pages.
- **A crawlable embed:** `<video>`, or an `<iframe>` from a known platform, present in the HTML rather than loaded only after a click.
- **VideoObject markup** with `name`, `thumbnailUrl` and `uploadDate`, which Google requires, plus `description`, `duration`, and `contentUrl` or `embedUrl`. Mark key moments with Clip or SeekToAction.
- **A thumbnail** at a stable, crawlable URL, at least 60 × 30 pixels.
- **Captions** that are accurate, or a transcript.
- YouTube channels and video descriptions are covered by `improving-ai-citations`.

## News
- **Original reporting,** or substantial analysis. Credit the source of anything aggregated.
- **A byline** with the author's name, linking to an author page with their background (`building-search-authority`).
- **Dates:** visible published and updated dates that match `datePublished` and `dateModified` in the NewsArticle (or Article) markup. Update them only for substantive changes (`maintaining-content-freshness`).
- **Transparency:** contact details, an editorial policy and a corrections policy, and clear labels for opinion and sponsored content.
- **Discovery:** Google finds eligible news content automatically, with no submission step, provided it follows Google News's content policies. A news sitemap can list articles from the last two days.

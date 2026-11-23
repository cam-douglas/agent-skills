# Server rendering for crawlers

Read this when the checker flags a client-rendered page, or when a route's content, Tier 2 text, links or JSON-LD appear only after JavaScript runs. The goal is raw content parsing: a crawler that never runs scripts gets the whole page in the first response, with no rendering delay.

## Contents
- Why it matters
- What must be in the server HTML
- How to tell
- Fixes by framework
- Patterns that hide content
- Keeping client JavaScript small
- What not to do

## Why it matters
- **AI crawlers.** Studies of crawler traffic found that OpenAI's and Anthropic's crawlers fetch JavaScript files but don't run them. Content that appears only after scripts run doesn't exist for them, or for any crawler that reads raw HTML.
- **Googlebot** renders JavaScript in a later pass, which can lag the first crawl and fails on script errors, timeouts and blocked resources. Google's AI features draw on Google's index, so they see only what Googlebot managed to render.
- **Speed.** Server HTML paints sooner (LCP), and its text can be parsed at once.

## What must be in the server HTML
- the H1, the lead and every answer
- the Tier 2 `<details>` content
- internal links, as real `<a href>` elements
- the title, meta description, canonical and robots meta tags
- the JSON-LD graph
- prices, availability, dates and every other fact the page states

## How to tell
1. `python3 scripts/check_page.py <url>`: fewer than 50 words, or an empty app root such as `<div id="root">`, is a blocker.
2. `curl -sL <url> | grep -c "<a sentence from the page>"` prints 0 when that sentence is rendered in the browser.
3. With a browser tool, compare the page's visible text with the curl output. Anything missing from curl is client-rendered.
4. Look at the build output. A single-page app emits one `index.html` with an empty root; static and server builds emit HTML per route, or render it per request.

## Fixes by framework

| Stack | Server-rendered by default? | Fix |
|---|---|---|
| Next.js, App Router | Yes. Server components render on the server, and client components are pre-rendered there too | Fetch the page's content in server components, not in `useEffect` or client-only data hooks. Don't load content through `dynamic(() => …, { ssr: false })`. Generate content pages statically (`generateStaticParams`), with revalidation |
| Next.js, Pages Router | Only through its data functions | Load content in `getStaticProps` (with `getStaticPaths`) or `getServerSideProps`, not in the browser |
| React single-page app (Vite, Create React App) | No | Move the content routes to a framework that renders on the server or at build time (Next.js, React Router in framework mode with pre-rendering, Astro), or pre-render those routes at build time |
| Vue single-page app | No | Move to Nuxt, or pre-render the content routes |
| Nuxt | Yes (`ssr: true`) | Don't set `ssr: false`. Keep content out of `<ClientOnly>`. Pre-render content routes with `routeRules` |
| SvelteKit | Yes | Don't set `export const ssr = false` on content routes. Set `export const prerender = true` where the content is static |
| Astro | Yes, static by default | Keep content out of `client:only` islands, which render nothing on the server. `client:load` and `client:visible` islands are rendered on the server first |
| Angular | No, unless server rendering is added | Add it with `ng add @angular/ssr`, and pre-render the static routes |
| Gatsby, Hugo, Eleventy, Jekyll, Docusaurus | Yes, static | Check plugins and widgets that inject content in the browser |
| WordPress | Yes | Check page builders, blocks and plugins that load content by AJAX, and lazy-load plugins that hide text |
| Shopify | Yes (Liquid) | Prefer apps that render reviews, FAQs and specifications into Liquid or metafields over apps that inject them with JavaScript |

## Patterns that hide content
- **Content fetched after load** from an API in the browser. Render it on the server, as markup, not only as a JSON blob.
- **Tabs, accordions and "read more" that fetch on click.** Keep their content in the HTML: `<details>`, or panels present in the DOM at load.
- **Links built from `onClick` handlers or buttons.** Use `<a href>`.
- **Infinite scroll with no paginated URLs.** Give each page of results its own URL, and link to it.
- **Text only in images, canvas or video.** Put it in HTML too.
- **Cookie walls or interstitials that replace the content.** Overlay them instead, leaving the content in the HTML.
- **JSON-LD added by a tag manager or a client script.** Google may run it; AI crawlers won't. Render it on the server.
- **robots.txt rules blocking script and style paths,** such as `/_next/` or `/static/`. Googlebot needs them to render.

## Keeping client JavaScript small
- Ship content as HTML, and hydrate only the interactive parts (server components, islands).
- Defer third-party scripts, and load chat widgets and trackers after the content.
- Watch Core Web Vitals. Less JavaScript usually improves INP and LCP as well.

## What not to do
- **Dynamic rendering,** serving bots a pre-rendered copy and users a client app, is a workaround Google no longer recommends. If a site must use it for now, both versions must hold the same content, or it's cloaking.
- Detect AI crawlers in order to serve them different text.
- Treat Googlebot's rendering as proof that AI crawlers can read the page.

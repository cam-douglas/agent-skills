#!/usr/bin/env python3
"""Checks pages for search and AI-answer readiness, as a crawler that doesn't run JavaScript sees them.

  python3 check_page.py <url-or-html-file> [more ...]   a line per page, then each problem
  python3 check_page.py --robots <site-url>              which search and AI crawlers robots.txt lets in
  python3 check_page.py --sitemap <sitemap-url-or-file>  lastmod freshness, and the URLs gone stale
  --facts <brand-facts.json>                             also compare each page with the brand-facts file

Exit code 0: nothing blocks. 1: a page has a blocker, robots.txt or the sitemap is unreachable, or robots.txt
blocks Googlebot or Bingbot. 2: bad usage. Python 3.8+, standard library only. It fetches only the URLs given,
plus robots.txt and the sitemaps a sitemap index lists.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
import zlib
from collections import Counter
from datetime import date, timedelta
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

UA = "Mozilla/5.0 (compatible; check-page/1.0)"
CRAWLERS = [  # (robots.txt token, what it feeds)
    ("Googlebot", "Google Search, AI Overviews and AI Mode"),
    ("Google-Extended", "Gemini training and grounding, not Search"),
    ("Bingbot", "Bing and Copilot"),
    ("OAI-SearchBot", "ChatGPT search"),
    ("ChatGPT-User", "pages ChatGPT users ask for"),
    ("GPTBot", "OpenAI model training"),
    ("Claude-SearchBot", "Claude search"),
    ("Claude-User", "pages Claude users ask for"),
    ("ClaudeBot", "Anthropic model training"),
    ("PerplexityBot", "Perplexity answers"),
    ("Perplexity-User", "pages Perplexity users ask for"),
    ("Applebot", "Siri and Spotlight"),
    ("Applebot-Extended", "Apple model training"),
    ("Amazonbot", "Alexa and Amazon"),
    ("CCBot", "Common Crawl, used by many models"),
]
MUST_CRAWL = {"Googlebot", "Bingbot"}

WEBPAGE = {"WebPage", "AboutPage", "CheckoutPage", "CollectionPage", "ContactPage", "FAQPage", "ItemPage",
           "MedicalWebPage", "ProfilePage", "QAPage", "RealEstateListing", "SearchResultsPage"}
REVIEW = {"Review", "ClaimReview", "CriticReview", "EmployerReview", "MediaReview", "Recommendation", "UserReview"}
PRODUCT = {"Product", "IndividualProduct", "ProductCollection", "ProductGroup", "ProductModel", "SomeProducts",
           "Vehicle", "Car", "Motorcycle"}
ARTICLE = {"Article", "AdvertiserContentArticle", "AnalysisNewsArticle", "APIReference", "BackgroundNewsArticle",
           "BlogPosting", "LiveBlogPosting", "MedicalScholarlyArticle", "NewsArticle", "OpinionNewsArticle",
           "Report", "ReportageNewsArticle", "ReviewNewsArticle", "SatiricalArticle", "ScholarlyArticle",
           "TechArticle"}
NAMED = {"Person", "Product", "Question"}  # plus every *Organization and *Business type
PLACEMENT = {  # property: (types schema.org defines it on, where it belongs)
    "reviewedBy": (WEBPAGE, "the WebPage node"),
    "lastReviewed": (WEBPAGE, "the WebPage node"),
    "significantLink": (WEBPAGE, "the WebPage node (for sources, use citation on the article)"),
    "positiveNotes": (REVIEW | PRODUCT, "a Review or Product node"),
    "negativeNotes": (REVIEW | PRODUCT, "a Review or Product node"),
    "reviewAspect": (REVIEW | {"Rating", "AggregateRating", "Guide"}, "the Review node"),
    "hasMeasurement": (PRODUCT | {"Offer", "Certification", "SizeSpecification"}, "the Product, Offer or Certification measured"),
    "competencyRequired": ({"LearningResource", "Course", "Quiz", "Syllabus", "EducationalOccupationalCredential"},
                           "a LearningResource (on a TechArticle, use proficiencyLevel and dependencies)"),
    "proficiencyLevel": ({"TechArticle", "APIReference"}, "a TechArticle"),
    "dependencies": ({"TechArticle", "APIReference"}, "a TechArticle"),
}
NOT_SCHEMA = {"isoCode": "hasCertification with a Certification node"}

HIDDEN = {"script", "style", "noscript", "template", "title", "svg"}  # their text isn't visible
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
BLOCKS = HEADINGS | {"p", "div", "section", "article", "header", "footer", "main", "aside", "nav", "ul", "ol", "li",
                     "table", "details", "summary", "dl", "dt", "dd", "blockquote", "figure", "form"}
LISTS = {"ul", "ol", "table", "dl"}
CONTAINERS = {"main", "article", "nav", "aside", "footer", "header"}
PREAMBLE = re.compile(r"(in this (article|post|guide|page|blog)|welcome to|have you ever|are you (looking|wondering)"
                      r"|in today['’]s|whether you['’]re|if you['’]ve ever|let['’]s (dive|explore|take a look)"
                      r"|look no further|when it comes to|great question)\b", re.I)
PRONOUNS = {"it", "its", "this", "that", "these", "those", "they", "their", "he", "she"}
GENERIC = {"click here", "here", "read more", "learn more", "more", "find out more", "continue reading", "see more",
           "this", "this page", "link"}
APP_ROOT = re.compile(r"<div[^>]*\bid=[\"']?(root|app|__next|__nuxt|___gatsby|svelte)\b[\"']?[^>]*>\s*</div>", re.I)
ISO_DAY = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
SITEMAP_ENTRY = re.compile(r"<(?:\w+:)?(url|sitemap)>(.*?)</(?:\w+:)?\1>", re.S)
LOC = re.compile(r"<(?:\w+:)?loc>\s*(.*?)\s*</(?:\w+:)?loc>", re.S)
LASTMOD = re.compile(r"<(?:\w+:)?lastmod>\s*(.*?)\s*</(?:\w+:)?lastmod>", re.S)


class Page(HTMLParser):
    """Collects what the checks need from raw HTML."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang, self.title, self.meta, self.canonicals = None, "", {}, []
        self.headings, self.answers, self.jsonld, self.text = [], [], [], []
        self.details = self.nosnippet = self.no_alt = 0
        self.content = {"main": [], "article": [], "body": []}  # visible text per area, page chrome left out
        self.paragraphs, self.links, self.tables, self.times = [], [], [], []
        self._hidden, self._capture, self._buf, self._question = [], None, [], None
        self._depth, self._words, self._start, self._link, self._open_tables = Counter(), Counter(), None, None, []

    def areas(self):
        """The content areas the parser is in; none inside navigation, an aside, a footer or the site header."""
        d = self._depth
        if d["nav"] or d["aside"] or d["footer"] or (d["header"] and not (d["main"] or d["article"])):
            return ()
        return ("body",) + (("main",) if d["main"] else ()) + (("article",) if d["article"] else ())

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if "data-nosnippet" in a:
            self.nosnippet += 1
        if tag in BLOCKS and (self._capture == "p" or self._capture in HEADINGS):
            self._flush()  # an implied end tag
        if tag in LISTS and self._question and not self._capture:
            self.answers.append((self._question, 0, ""))  # answered by a list or table with no paragraph first
            self._question = None
        if tag in CONTAINERS:
            self._depth[tag] += 1
        if tag == "html":
            self.lang = a.get("lang") or None
        elif tag == "meta" and (a.get("name") or a.get("property")):
            self.meta[(a.get("name") or a.get("property")).lower()] = a.get("content", "")
        elif tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonicals.append(a.get("href", ""))
        elif tag == "img" and not self._hidden:
            if "alt" not in a:
                self.no_alt += 1
            elif a["alt"].strip():
                self._visible(a["alt"])
        elif tag == "details":
            self.details += 1
        elif tag == "time" and a.get("datetime") and not self._hidden:
            self.times.append(a["datetime"])
        elif tag == "a" and a.get("href") and not self._hidden:
            self._link = (a["href"], [], self.areas())
        elif tag == "table":
            self._open_tables.append([False, False])  # [has a header cell, merges cells]
        elif tag in ("th", "td") and self._open_tables:
            self._open_tables[-1][0] |= tag == "th"
            self._open_tables[-1][1] |= any(a.get(k, "1").strip() not in ("", "1") for k in ("rowspan", "colspan"))
        if tag in HIDDEN:
            outer = not self._hidden
            self._hidden.append(tag)
            if tag == "title" and outer and not self.title:  # not an <svg> title
                self._capture, self._buf = "title", []
            elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
                if self._capture:
                    self._flush()
                self._capture, self._buf = "jsonld", []
        elif (tag == "p" or tag in HEADINGS) and not self._hidden:
            self._capture, self._buf = tag, []
            if tag == "p":
                self._start = (dict(self._words), self.areas())

    def handle_endtag(self, tag):
        if tag in HIDDEN:
            if tag in self._hidden:
                while self._hidden.pop() != tag:
                    pass
            if self._capture in ("title", "jsonld") and tag in ("title", "script"):
                self._flush()
        elif tag == self._capture:
            self._flush()
        if tag == "a" and self._link:
            href, label, areas = self._link
            self.links.append((href, " ".join(" ".join(label).split()), areas))
            self._link = None
        elif tag == "table" and self._open_tables:
            self.tables.append(tuple(self._open_tables.pop()))
        elif tag in CONTAINERS and self._depth[tag]:
            self._depth[tag] -= 1

    def handle_data(self, data):
        if self._capture in ("title", "jsonld") or (self._capture and not self._hidden):
            self._buf.append(data)
        if not self._hidden and data.strip():
            self._visible(data)

    def _visible(self, data):
        self.text.append(data)
        if self._link:
            self._link[1].append(data)
        for area in self.areas():
            self.content[area].append(data)
            self._words[area] += len(data.split())

    def close(self):
        super().close()
        if self._capture:
            self._flush()
        self.tables += [tuple(t) for t in self._open_tables]
        self._open_tables = []

    def _flush(self):
        kind, raw = self._capture, "".join(self._buf)
        self._capture, self._buf = None, []
        text = " ".join(raw.split())
        if kind == "title":
            self.title = text
        elif kind == "jsonld":
            self.jsonld.append(raw)
        elif kind in HEADINGS:
            self.headings.append((int(kind[1]), text))
            self._question = text if text.endswith("?") else None
        elif kind == "p":
            if self._start:
                self.paragraphs.append((*self._start, text))  # (words before it per area, its areas, text)
                self._start = None
            if self._question and text:
                self.answers.append((self._question, len(text.split()), text.split()[0]))
                self._question = None


def as_list(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def types_of(node):
    return {str(t).rsplit("/", 1)[-1].split(":")[-1] for t in as_list(node.get("@type"))}


def walk(value):
    """Every object inside a JSON value, nested ones included."""
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def top_nodes(data):
    if isinstance(data, list):
        return [node for item in data for node in top_nodes(item)]
    if isinstance(data, dict):
        graph = data.get("@graph")
        return [n for n in graph if isinstance(n, dict)] if isinstance(graph, list) else [data]
    return []


def norm(text):
    return " ".join(re.sub(r"[^\w]+", " ", re.sub(r"<[^>]+>", " ", str(text)).lower()).split())


def on_page(value, page_text):
    want = norm(value)
    if len(want) > 100:
        want = want[:100].rsplit(" ", 1)[0]
    return want in page_text


def item_list(value):
    items = value.get("itemListElement") if isinstance(value, dict) else None
    return isinstance(items, list) and bool(items) and all(isinstance(i, dict) and i.get("name") for i in items)


def day(value):
    """The calendar date an ISO 8601 value starts with, or None."""
    match = ISO_DAY.match(str(value).strip())
    try:
        return date(*map(int, match.groups())) if match else None
    except ValueError:
        return None


def check_jsonld(blocks, text, blockers, warnings, times=()):
    """Adds the JSON-LD problems; returns the top-level nodes and the page's latest modified date."""
    if not blocks:
        warnings.append("no JSON-LD structured data")
    page_text, digits = norm(text), re.sub(r"\D", "", text)
    shown, today, modified = {d for d in map(day, times) if d}, date.today(), None
    nodes, defined, refs = [], {}, []
    for n, raw in enumerate(blocks, 1):
        try:
            data = json.loads(raw)
        except ValueError as exc:
            blockers.append(f"JSON-LD block {n} doesn't parse: {exc}")
            continue
        for item in as_list(data):
            if isinstance(item, dict) and "schema.org" not in json.dumps(item.get("@context", "")):
                warnings.append(f"JSON-LD block {n} has no schema.org @context")
        nodes += top_nodes(data)
        for obj in walk(data):
            if "@id" not in obj:
                continue
            if len(obj) > 1:  # a definition; {"@id": ...} alone is a reference
                defined.setdefault(str(obj["@id"]), []).append(obj)
            else:
                refs.append(str(obj["@id"]))
    by_id = {}
    for id_, objs in defined.items():
        kinds = {"/".join(sorted(types_of(o))) for o in objs if types_of(o)}
        if len(kinds) > 1:
            blockers.append(f"JSON-LD @id {id_} names different entities ({', '.join(sorted(kinds))}); give each its own @id")
        if not id_.startswith(("http://", "https://")):
            warnings.append(f"JSON-LD @id {id_} isn't an absolute URL, so pages can't share the entity")
        by_id[id_] = {k: v for o in objs for k, v in o.items()}
    for id_ in sorted(set(refs) - set(defined)):
        warnings.append(f"JSON-LD refers to {id_}, which this page doesn't define; Google won't fetch it from another page")

    for obj in (o for node in nodes for o in walk(node)):
        types = types_of(obj)
        if not types:
            continue
        label = "/".join(sorted(types))
        for prop, (allowed_on, home) in PLACEMENT.items():
            if prop in obj and not types & allowed_on:
                warnings.append(f"JSON-LD {label} has {prop}; schema.org defines it on {home}")
        for prop, use in NOT_SCHEMA.items():
            if prop in obj:
                warnings.append(f"JSON-LD {label} has {prop}, which isn't a schema.org property; use {use}")
        for prop in ("positiveNotes", "negativeNotes"):
            if prop in obj and not item_list(obj[prop]):
                warnings.append(f"JSON-LD {label}.{prop}: Google reads pros and cons only as an ItemList of ListItem with position and name")
        for url in as_list(obj.get("sameAs")):
            parts = urlparse(str(url))
            if parts.netloc and parts.path in ("", "/") and not parts.query:
                warnings.append(f"JSON-LD {label}.sameAs {url} is a bare domain; use the exact profile or article URL")

    for node in nodes:
        types = types_of(node)
        label = "/".join(sorted(types)) or "node"
        if types & ARTICLE:
            need = ("headline", "image", "datePublished", "dateModified", "author")
        elif "Organization" in types and "parentOrganization" not in node:
            need = ("name", "url", "logo")
        elif "LocalBusiness" in types:
            need = ("name", "address")
        elif types & REVIEW:
            need = ("itemReviewed", "author")
        elif types & NAMED or any(t.endswith(("Organization", "Business")) for t in types):
            need = ("name",)
        else:
            need = ()
        missing = [p for p in need if p not in node]
        if missing:
            warnings.append(f"JSON-LD {label} lacks {', '.join(missing)}")
        for author in (a for a in as_list(node.get("author")) if isinstance(a, dict)):
            ref = str(author.get("@id", ""))
            if ref and ref not in by_id:
                continue  # dangling, reported above
            if not by_id.get(ref, author).get("name"):
                warnings.append(f"JSON-LD {label}.author has no name")
        if "Person" in types and not {"url", "sameAs"} & set(node):
            warnings.append(f"JSON-LD Person {str(node.get('name', ''))[:40]!r} has no url or sameAs; "
                            "link their author page and external profiles")
        geo = node.get("geo")
        if "LocalBusiness" in types and isinstance(geo, dict):
            for axis in ("latitude", "longitude"):
                if len(str(geo.get(axis, "")).partition(".")[2]) < 5:
                    warnings.append(f"JSON-LD {label}.geo.{axis} has fewer than 5 decimal places")
        facts = [("headline", node.get("headline"))]
        if types & NAMED or any(t.endswith(("Organization", "Business")) for t in types):
            facts.append(("name", node.get("name")))
        if isinstance(node.get("address"), dict):
            facts.append(("streetAddress", node["address"].get("streetAddress")))
        if "FAQPage" in types:
            for q in (q for q in as_list(node.get("mainEntity")) if isinstance(q, dict)):
                answer = q.get("acceptedAnswer")
                facts += [("question", q.get("name")), ("answer", answer.get("text") if isinstance(answer, dict) else None)]
        for prop, value in facts:
            if isinstance(value, str) and not on_page(value, page_text):
                warnings.append(f"JSON-LD {label} {prop} isn't on the page: {value[:60]!r}")
        phone = re.sub(r"\D", "", str(node.get("telephone", "")))[-8:]
        if phone and phone not in digits:
            warnings.append(f"JSON-LD {label} telephone isn't on the page")
        stamps = {p: node[p] for p in ("datePublished", "dateModified", "lastReviewed") if isinstance(node.get(p), str)}
        for prop, value in stamps.items():
            when = day(value)
            if when is None:
                warnings.append(f"JSON-LD {label}.{prop} {value[:40]!r} isn't an ISO 8601 date")
            elif when > today + timedelta(days=1):
                warnings.append(f"JSON-LD {label}.{prop} {value} is in the future")
        published, changed = day(stamps.get("datePublished", "")), day(stamps.get("dateModified", ""))
        if published and changed and changed < published:
            warnings.append(f"JSON-LD {label}.dateModified is earlier than its datePublished")
        latest = changed or published
        if latest and types & (ARTICLE | WEBPAGE):
            modified = max(modified, latest) if modified else latest
            if types & ARTICLE and latest not in shown:
                warnings.append(f"JSON-LD {label} date {latest} isn't shown on the page in a <time datetime> element")
    return nodes, modified


def usable(value):
    """A filled-in brand fact: a string that isn't empty or a [placeholder]."""
    return isinstance(value, str) and value.strip() != "" and "[" not in value


def check_facts(facts, nodes, page_text, warnings):
    """Warns wherever the page's JSON-LD or text departs from the brand-facts file (building-search-authority)."""
    def clean(prop, value):
        value = " ".join(str(value).split())
        if prop.endswith("telephone"):
            return re.sub(r"\D", "", value)[-8:]
        return value.lower().rstrip("/") if prop.endswith(("url", "email")) else value

    def compare(label, node, wanted):
        for prop, want in wanted:
            have = node
            for key in prop.split("."):
                have = have.get(key) if isinstance(have, dict) else None
            if usable(want) and isinstance(have, (str, int, float)) and clean(prop, have) != clean(prop, want):
                warnings.append(f"brand facts: {label}.{prop} is {str(have)[:60]!r}, not {want[:60]!r}")

    def profiles(label, node, urls):
        want = {str(u).rstrip("/") for u in as_list(urls) if str(u).startswith("http")}
        missing = sorted(want - {str(u).rstrip("/") for u in as_list(node.get("sameAs"))})
        if missing:
            warnings.append(f"brand facts: {label}.sameAs lacks {len(missing)} profile(s), such as {missing[0]}")

    org = facts.get("organization") if isinstance(facts.get("organization"), dict) else {}
    orgs = sorted((n for n in nodes if any(t.endswith("Organization") for t in types_of(n)) and "parentOrganization" not in n),
                  key=lambda n: not str(n.get("@id", "")).endswith("#organization"))
    if orgs:
        ids, address = org.get("identifiers") or {}, org.get("address") or {}
        compare("Organization", orgs[0],
                [(p, org.get(p)) for p in ("name", "legalName", "url", "telephone", "email", "foundingDate")]
                + [("description", org.get("oneSentenceDescription"))]
                + [(p, ids.get(p)) for p in ("taxID", "vatID", "duns", "leiCode")]
                + [(f"address.{p}", v) for p, v in address.items()])
        profiles("Organization", orgs[0], org.get("sameAs"))
    if usable(org.get("name")) and norm(org["name"]) not in page_text:
        warnings.append(f"brand facts: the name {org['name']!r} isn't on the page")
    by_name = {norm(n["name"]): n for n in nodes if isinstance(n.get("name"), str)}
    for group, fields in (("people", lambda f: [("jobTitle", f.get("jobTitle"))]),
                          ("offerings", lambda f: [("description", f.get("oneSentenceDefinition"))]),
                          ("locations", lambda f: [("telephone", f.get("telephone"))]
                           + [(f"address.{p}", v) for p, v in (f.get("address") or {}).items()])):
        for item in (i for i in as_list(facts.get(group)) if isinstance(i, dict) and usable(i.get("name"))):
            node = by_name.get(norm(item["name"]))
            if node:
                compare(repr(item["name"]), node, fields(item))
                profiles(repr(item["name"]), node, item.get("sameAs"))


def check_lead(paragraphs, area, warnings):
    """The main content should open with a full paragraph, within its first 100 words, and with no preamble."""
    lead = next(((before.get(area, 0), text) for before, areas, text in paragraphs
                 if area in areas and len(text.split()) >= 20 and not text.startswith("By ")), None)
    if lead is None:
        warnings.append("no paragraph of 20 or more words in the main content; open it with a self-contained answer")
        return
    offset, text = lead
    if offset > 100:
        warnings.append(f"the first full paragraph starts at word {offset} of the main content; "
                        "put a self-contained answer in the first 100 words")
    if PREAMBLE.match(text):
        warnings.append(f"the first full paragraph opens with preamble ({' '.join(text.split()[:5])} …); open with the answer")


def check_links(links, area, url, warnings):
    """Contextual links in the main content: enough internal ones, and anchor text that names the target."""
    host, internal, generic = urlparse(url).netloc.lower() if url else "", 0, set()
    for href, label, areas in links:
        if area not in areas:
            continue
        parts = urlparse(href.strip())
        if parts.scheme in ("", "http", "https"):
            internal += parts.netloc.lower() == host if parts.netloc else bool(parts.path or parts.query)
        if label.lower().strip(" .:!›»→") in GENERIC:
            generic.add(label)
    if internal < 3:
        warnings.append(f"{internal} internal links in the main content; link the pillar page and two or more related pages")
    if generic:
        warnings.append("links with generic anchor text: " + ", ".join(sorted(map(repr, generic))[:5]) + "; name the target instead")


def same_url(url):
    parts = urlparse(url)
    return parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/") or "/", parts.query


def audit(html, status=200, x_robots=(), url=None, facts=None, lastmod=None):
    """Blockers, warnings and counts for one page's raw HTML."""
    page = Page()
    page.feed(html)
    page.close()
    blockers, warnings = [], []
    tokens = set(re.split(r"[,\s]+", " ".join([page.meta.get("robots", ""), page.meta.get("googlebot", ""), *x_robots]).lower()))
    if status != 200:
        blockers.append(f"HTTP {status}; indexable pages must return 200")
    if tokens & {"noindex", "none"}:
        blockers.append("noindex: search engines and AI answers will drop this page")
    if tokens & {"nosnippet", "max-snippet:0"}:
        blockers.append("nosnippet or max-snippet:0: snippets, AI Overviews and AI Mode can't quote this page")
    text = " ".join(page.text)
    words = len(text.split())
    if words < 50:
        root = APP_ROOT.search(html)
        cause = (f'an empty <div id="{root.group(1)}"> means the app renders in the browser' if root
                 else "the content probably renders in the browser")
        blockers.append(f"only {words} words in the raw HTML: {cause}, which most AI crawlers never run")
    elif words < 150:
        warnings.append(f"only {words} words in the raw HTML: thin, or partly rendered in the browser")
    if not page.title:
        blockers.append("no <title>")
    elif not 30 <= len(page.title) <= 65:
        warnings.append(f"title is {len(page.title)} characters; aim for about 50-60")
    description = page.meta.get("description", "").strip()
    if not description:
        warnings.append("no meta description")
    elif not 70 <= len(description) <= 160:
        warnings.append(f"meta description is {len(description)} characters; aim for about 120-160")
    h1 = [t for level, t in page.headings if level == 1]
    if len(h1) != 1:
        warnings.append(f"{len(h1)} h1 headings; use exactly one")
    if not page.lang:
        warnings.append("no lang attribute on <html>")
    if "viewport" not in page.meta:
        warnings.append("no viewport meta tag")
    if len(page.canonicals) != 1:
        warnings.append(f"{len(page.canonicals)} canonical links; use exactly one")
    elif url and same_url(urljoin(url, page.canonicals[0])) != same_url(url):
        warnings.append(f"canonical points to {page.canonicals[0]}, not this URL")
    if page.no_alt:
        warnings.append(f"{page.no_alt} images have no alt attribute")
    if page.nosnippet:
        warnings.append(f"{page.nosnippet} elements are marked data-nosnippet, so snippets and AI answers can't quote them")
    off = [f"{q!r} ({n})" for q, n, _ in page.answers if not 40 <= n <= 60]
    if off:
        warnings.append("answers outside 40-60 words: " + "; ".join(off))
    vague = [f"{q!r} ({first})" for q, _, first in page.answers if first.lower().strip(",.;:") in PRONOUNS]
    if vague:
        warnings.append("answers open with a pronoun, so a quoted passage loses its subject: " + "; ".join(vague))
    if words >= 50:
        area = "main" if page.content["main"] else "article" if page.content["article"] else "body"
        check_lead(page.paragraphs, area, warnings)
        check_links(page.links, area, url, warnings)
    bare = sum(1 for has_header, _ in page.tables if not has_header)
    merged = sum(1 for _, merges in page.tables if merges)
    if bare:
        warnings.append(f"{bare} table(s) have no header cells (<th>); give every column a header, with its unit")
    if merged:
        warnings.append(f"{merged} table(s) merge cells (rowspan or colspan), which breaks when AI pipelines convert them to markdown")
    nodes, modified = check_jsonld(page.jsonld, text, blockers, warnings, page.times)
    if facts:
        check_facts(facts, nodes, norm(text), warnings)
    if lastmod and modified:
        stamp = day(lastmod)
        if stamp is None or abs((stamp - modified).days) > 1:
            warnings.append(f"sitemap lastmod {lastmod} doesn't match the page's dateModified {modified}")
    return {"blockers": blockers, "warnings": warnings, "words": words, "details": page.details, "nodes": len(nodes)}


def parse_robots(text):
    """robots.txt as ([(agents, [(allow, pattern)])], sitemaps), grouped the way RFC 9309 groups them."""
    groups, sitemaps, agents, rules = [], [], [], []
    for raw in text.splitlines():
        key, sep, value = raw.split("#", 1)[0].partition(":")
        key, value = key.strip().lower(), value.strip()
        if not sep:
            continue
        if key == "user-agent":
            if rules:  # a user-agent line after rules starts the next group
                groups.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow") and agents:
            rules.append((key == "allow", value))
        elif key == "sitemap":
            sitemaps.append(value)
    if agents:
        groups.append((agents, rules))
    return groups, sitemaps


def rule_matches(pattern, path):
    anchored = pattern.endswith("$")
    body = pattern[:-1] if anchored else pattern
    return re.match(".*".join(re.escape(part) for part in body.split("*")) + ("$" if anchored else ""), path) is not None


def allowed(groups, agent, path):
    """RFC 9309: the groups naming this agent (else '*'), then the longest matching rule; Allow wins a tie."""
    token = agent.lower()
    chosen = [r for names, r in groups if token in names] or [r for names, r in groups if "*" in names]
    best = None
    for rules in chosen:
        for allow, pattern in rules:
            if pattern and rule_matches(pattern, path) and (best is None or (len(pattern), allow) > best):
                best = (len(pattern), allow)
    return True if best is None else best[1]


def parse_sitemap(xml):
    """An XML sitemap as ([(page URL, lastmod or None)], [child sitemap URLs])."""
    pages, children = [], []
    for kind, body in SITEMAP_ENTRY.findall(xml):
        loc, stamp = LOC.search(body), LASTMOD.search(body)
        if not loc:
            continue
        url = unescape(loc.group(1)).strip()
        if kind == "sitemap":
            children.append(url)
        else:
            pages.append((url, stamp.group(1) if stamp else None))
    return pages, children


def sitemap_warnings(entries, today, stale_days):
    """Freshness problems in [(url, lastmod)], and the URLs unchanged for over stale_days, oldest first."""
    warnings, dated, bad, future = [], [], [], []
    missing = sum(1 for _, stamp in entries if not stamp)
    if missing:
        warnings.append(f"{missing} of {len(entries)} URLs have no lastmod")
    for url, stamp in entries:
        when = day(stamp) if stamp else None
        if stamp and when is None:
            bad.append(f"{stamp!r} ({url})")
        elif when and when > today + timedelta(days=1):
            future.append(f"{stamp} ({url})")
        elif when:
            dated.append((when, url))
    if bad:
        warnings.append(f"{len(bad)} lastmod values aren't ISO 8601 dates, such as {bad[0]}")
    if future:
        warnings.append(f"{len(future)} lastmod values are in the future, such as {future[0]}")
    common = Counter(stamp for _, stamp in entries if stamp).most_common(1)
    if len(entries) >= 10 and common and common[0][1] >= 0.9 * len(entries):
        warnings.append(f"{common[0][1]} of {len(entries)} URLs share lastmod {common[0][0]}: "
                        "probably the build time, not each page's last real change")
    stale = sorted((when, url) for when, url in dated if (today - when).days > stale_days)
    return warnings, stale


def gunzip(body, limit):
    """The body itself, or its decompressed content (up to limit bytes) if it's gzipped, as .xml.gz sitemaps are."""
    return zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(body, limit) if body[:2] == b"\x1f\x8b" else body


def fetch(url, ua, limit=5_000_000):
    request = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "text/html,*/*;q=0.8"})
    try:
        response = urllib.request.urlopen(request, timeout=20)
    except urllib.error.HTTPError as exc:  # error pages still have headers and a body
        response = exc
    try:
        body = gunzip(response.read(limit), limit)
        charset = response.headers.get_content_charset() or "utf-8"
        try:
            text = body.decode(charset, "replace")
        except LookupError:
            text = body.decode("utf-8", "replace")
        return response.getcode(), response.geturl(), response.headers.get_all("X-Robots-Tag") or [], text
    finally:
        response.close()


def report_page(target, ua, facts=None, lastmods=None):
    try:
        if Path(target).is_file():
            result = audit(Path(target).read_text(encoding="utf-8", errors="replace"), facts=facts)
        elif target.startswith(("http://", "https://")):
            status, final, x_robots, html = fetch(target, ua)
            stamp = (lastmods or {}).get(same_url(final)) or (lastmods or {}).get(same_url(target))
            result = audit(html, status, x_robots, final, facts=facts, lastmod=stamp)
        else:
            print(f"FAIL {target}: not a URL or a readable file")
            return True
    except (urllib.error.URLError, OSError, ValueError) as exc:
        print(f"FAIL {target}: couldn't fetch it ({exc})")
        return True
    blockers, warnings = result["blockers"], result["warnings"]
    label = "FAIL" if blockers else "WARN" if warnings else "OK"
    print(f"{label:4} {target}: {len(blockers)} blockers, {len(warnings)} warnings "
          f"({result['words']} words, {result['details']} details, {result['nodes']} JSON-LD nodes)")
    for message in blockers:
        print(f"  blocker  {message}")
    for message in warnings:
        print(f"  warning  {message}")
    return bool(blockers)


def report_robots(site, ua):
    parts = urlparse(site)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        print(f"FAIL {site}: --robots needs a site URL such as https://example.com/")
        return True
    robots = f"{parts.scheme}://{parts.netloc}/robots.txt"
    path = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
    try:
        status, _, _, text = fetch(robots, ua)
    except (urllib.error.URLError, OSError, ValueError) as exc:
        status, text = None, str(exc)
    if status is None or status >= 500:
        print(f"FAIL {robots}: unreachable ({status or text}); crawlers treat the whole site as disallowed until it answers")
        return True
    groups, sitemaps = parse_robots(text) if status < 400 else ([], [])
    blocked = {token for token, _ in CRAWLERS if not allowed(groups, token, path)}
    note = "" if status < 400 else f" (HTTP {status}: no robots.txt, so every crawler may fetch everything)"
    print(f"{'FAIL' if blocked & MUST_CRAWL else 'OK':4} {robots} for {path}{note}")
    for token, feeds in CRAWLERS:
        print(f"  {'BLOCKED' if token in blocked else 'allowed':8} {token:18} {feeds}")
    if status < 400 and not sitemaps:
        print("  warning  no Sitemap line; add one that points at the XML sitemap")
    for url in sitemaps:
        print(f"  sitemap  {url}")
    return bool(blocked & MUST_CRAWL)


def report_sitemap(url, ua, stale_days):
    """Prints the sitemap's freshness; returns (failed, {normalised URL: lastmod})."""
    entries, queue, seen, problems = [], [url], [], []
    while queue and len(seen) < 50:
        current = queue.pop(0)
        if current in seen:
            continue
        seen.append(current)
        try:
            if Path(current).is_file():  # a built sitemap, before it's deployed
                status, xml = 200, gunzip(Path(current).read_bytes(), 50_000_000).decode("utf-8", "replace")
            else:
                status, _, _, xml = fetch(current, ua, limit=50_000_000)
        except (urllib.error.URLError, OSError, ValueError, zlib.error) as exc:
            problems.append(f"{current} ({exc})")
            continue
        if status != 200:
            problems.append(f"{current} (HTTP {status})")
            continue
        pages, children = parse_sitemap(xml)
        entries += pages
        queue += children
    if not entries:
        print(f"FAIL {url}: no sitemap URLs read" + (f": {'; '.join(problems)}" if problems else ""))
        return True, {}
    warnings, stale = sitemap_warnings(entries, date.today(), stale_days)
    warnings += [f"couldn't read {p}" for p in problems]
    dates = sorted(d for d in (day(s) for _, s in entries if s) if d)
    span = f", lastmod {dates[0]} to {dates[-1]}" if dates else ""
    print(f"{'WARN' if warnings or stale else 'OK':4} {url}: {len(entries)} URLs from {len(seen)} sitemap(s){span}")
    for message in warnings:
        print(f"  warning  {message}")
    if stale:
        print(f"  {len(stale)} URLs unchanged for over {stale_days} days, oldest first:")
        for when, page in stale[:20]:
            print(f"  stale    {when}  {page}")
    return False, {same_url(page): stamp for page, stamp in entries if stamp}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check pages as a crawler that doesn't run JavaScript sees them.")
    parser.add_argument("targets", nargs="*", help="URLs or local HTML files (a production build, not a dev server)")
    parser.add_argument("--robots", metavar="SITE_URL", help="report robots.txt access for search and AI crawlers")
    parser.add_argument("--sitemap", metavar="SITEMAP", help="report lastmod freshness for an XML sitemap or sitemap index, by URL or as a built file")
    parser.add_argument("--stale-days", type=int, default=365, metavar="DAYS",
                        help="with --sitemap, list the URLs unchanged for more than this many days (default 365)")
    parser.add_argument("--facts", metavar="JSON", help="compare each page's JSON-LD and text with this brand-facts file")
    parser.add_argument("--user-agent", default=UA, help="User-Agent header to send")
    args = parser.parse_args(argv)
    if not (args.targets or args.robots or args.sitemap):
        parser.print_usage(sys.stderr)
        return 2
    facts = None
    if args.facts:
        try:
            facts = json.loads(Path(args.facts).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"FAIL {args.facts}: can't read the brand facts ({exc})", file=sys.stderr)
            return 2
        if not isinstance(facts, dict):
            print(f"FAIL {args.facts}: the brand facts must be a JSON object", file=sys.stderr)
            return 2
    failed = report_robots(args.robots, args.user_agent) if args.robots else False
    lastmods = {}
    if args.sitemap:
        unread, lastmods = report_sitemap(args.sitemap, args.user_agent, args.stale_days)
        failed = unread or failed
    for target in args.targets:
        failed = report_page(target, args.user_agent, facts, lastmods) or failed
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

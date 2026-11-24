"""Tests for check_page.py. Run: python3 check_page_test.py"""
import contextlib
import gzip
import io
import json
import re
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_page import allowed, audit, parse_robots, parse_sitemap, report_sitemap, sitemap_warnings  # noqa: E402

ASSETS = HERE.parents[1] / "optimising-answer-passages" / "assets"

ANSWER = ("Generative engine optimisation is the practice of structuring a page so AI answer engines can "
          "understand, cite and summarise it. It extends keyword work with context: who the subject suits, "
          "when it is the best choice, and the evidence behind each claim, so a quoted passage still makes "
          "sense on its own.")
DETAIL = ("We tested forty client pages over six months and logged which passages each assistant quoted. "
          "Pages that answered in the first sentence under a question heading were quoted far more often "
          "than pages that opened with background, and pages with dated, sourced numbers were cited more "
          "often than pages with adjectives. The method, the page list and the raw counts are published "
          "with this article so others can repeat the test, and we update the figures every quarter.")
LINKS = ('<p>Read next: <a href="/geo/checklist/">the GEO checklist</a>, <a href="/aeo/">answer engine '
         'optimisation</a> and <a href="/guides/ai-search/">the AI search guide</a>.</p>')
GRAPH = {"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": "https://example.com/#organization", "name": "Example Studio",
     "url": "https://example.com/", "logo": "https://example.com/logo.png"},
    {"@type": "WebSite", "@id": "https://example.com/#website", "url": "https://example.com/", "name": "Example",
     "publisher": {"@id": "https://example.com/#organization"}},
    {"@type": "WebPage", "@id": "https://example.com/geo/#webpage", "url": "https://example.com/geo/",
     "isPartOf": {"@id": "https://example.com/#website"},
     "reviewedBy": {"@id": "https://example.com/people/ana/#person"}, "lastReviewed": "2026-11-01"},
    {"@type": "Article", "@id": "https://example.com/geo/#article",
     "mainEntityOfPage": {"@id": "https://example.com/geo/#webpage"},
     "headline": "What generative engine optimisation means for small sites",
     "image": ["https://example.com/geo.jpg"], "datePublished": "2026-10-01T09:00:00+10:00",
     "dateModified": "2026-11-01T09:00:00+10:00", "author": {"@id": "https://example.com/people/ana/#person"},
     "publisher": {"@id": "https://example.com/#organization"}},
    {"@type": "Person", "@id": "https://example.com/people/ana/#person", "name": "Ana Lopez",
     "url": "https://example.com/people/ana/", "sameAs": ["https://www.linkedin.com/in/ana-lopez-example"]},
]}
GOOD = f"""<!doctype html><html lang="en-AU"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Generative engine optimisation for small sites | Example</title>
<meta name="description" content="What generative engine optimisation is, how AI answer engines choose sources, and the changes that help a small site get cited.">
<link rel="canonical" href="https://example.com/geo/">
<script type="application/ld+json">{json.dumps(GRAPH)}</script>
</head><body>
<h1>What generative engine optimisation means for small sites</h1>
<p>By Ana Lopez, reviewed on <time datetime="2026-11-01">1 November 2026</time>.</p>
<h2>What is generative engine optimisation?</h2>
<p>{ANSWER}</p>
<details><summary>How we measured it</summary><p>{DETAIL}</p></details>
{LINKS}
<footer>Example Studio</footer>
</body></html>"""


def warnings_of(html, **kwargs):
    return "\n".join(audit(html, **kwargs)["warnings"])


class PageTest(unittest.TestCase):
    def test_a_good_page_is_clean(self):
        result = audit(GOOD, url="https://example.com/geo/")
        self.assertEqual((result["blockers"], result["warnings"]), ([], []))
        self.assertEqual((result["details"], result["nodes"]), (1, 5))

    def test_a_bad_page_reports_each_problem(self):
        bad = """<html><head><title>Bad</title><meta name="robots" content="noindex, max-image-preview:large">
        <script type="application/ld+json">{"@context": "https://schema.org", "@graph": [
          {"@type": "Organization", "@id": "https://x.test", "name": "X Labs", "isoCode": "ISO-9001:2015",
           "sameAs": ["https://wikipedia.org"]},
          {"@type": "Person", "@id": "https://x.test", "name": "Dr X"},
          {"@type": "TechArticle", "@id": "https://x.test/a#article", "headline": "Never shown",
           "reviewedBy": {"@id": "https://x.test"}, "author": {"@id": "https://x.test/#nobody"}}]}</script>
        <script type="application/ld+json">{"@context": "https://schema.org", broken}</script>
        </head><body><p>Short page about telemetry.</p></body></html>"""
        result = audit(bad)
        blockers, warnings = "\n".join(result["blockers"]), "\n".join(result["warnings"])
        for expected in ("noindex", "only 4 words", "doesn't parse", "names different entities"):
            self.assertIn(expected, blockers)
        for expected in ("isoCode", "has reviewedBy", "bare domain", "headline isn't on the page",
                         "doesn't define", "no meta description", "0 h1 headings", "title is 3 characters",
                         "Person 'Dr X' has no url or sameAs"):
            self.assertIn(expected, warnings)

    def test_a_client_rendered_page_is_a_blocker(self):
        spa = '<html lang="en"><head><title>App</title></head><body><div id="root"></div><script src="/app.js"></script></body></html>'
        blockers = "\n".join(audit(spa)["blockers"])
        self.assertIn("only 0 words", blockers)
        self.assertIn('empty <div id="root">', blockers)

    def test_snippet_controls_block_quoting(self):
        page = GOOD.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="max-snippet:0">')
        self.assertIn("nosnippet or max-snippet:0", "\n".join(audit(page)["blockers"]))
        self.assertIn("nosnippet or max-snippet:0", "\n".join(audit(GOOD, x_robots=["googlebot: nosnippet"])["blockers"]))

    def test_answer_lengths(self):
        long_answer = " ".join(["word"] * 100)
        page = GOOD.replace(ANSWER, long_answer).replace("</details>", "</details><h2>What do I need?</h2><ul><li>A site</li></ul>")
        warnings = warnings_of(page)
        self.assertIn("'What is generative engine optimisation?' (100)", warnings)
        self.assertIn("'What do I need?' (0)", warnings)

    def test_answers_name_their_subject(self):
        self.assertIn("answers open with a pronoun", warnings_of(GOOD.replace(ANSWER, "It is " + ANSWER)))

    def test_the_answer_comes_first(self):
        menu = "<ul>" + "".join(f"<li>Feature number {i}</li>" for i in range(40)) + "</ul>"
        late = GOOD.replace("<h2>What is generative", menu + "<h2>What is generative")
        offset = re.search(r"starts at word (\d+) of the main content", warnings_of(late))
        self.assertGreater(int(offset.group(1)), 100)
        self.assertIn("opens with preamble", warnings_of(GOOD.replace(ANSWER, "In this article, we look at " + ANSWER)))
        main = GOOD.replace("<h1>", menu + "<main><h1>").replace("<footer>", "</main><footer>")
        self.assertNotIn("starts at word", warnings_of(main))  # navigation outside <main> doesn't count

    def test_the_canonical_must_point_here(self):
        warnings = warnings_of(GOOD, url="https://example.com/other/")
        self.assertIn("canonical points to https://example.com/geo/", warnings)

    def test_links_and_anchor_text(self):
        self.assertIn("0 internal links in the main content", warnings_of(GOOD.replace(LINKS, "")))
        self.assertIn("generic anchor text: 'click here'", warnings_of(GOOD.replace(">the AI search guide<", ">click here<")))
        footer = GOOD.replace(LINKS, "").replace("<footer>", "<footer>" + LINKS)
        self.assertIn("0 internal links", warnings_of(footer))  # footer links aren't contextual

    def test_tables_need_headers_and_no_merged_cells(self):
        table = '<table><tr><td>Plan</td><td colspan="2">Price</td></tr></table>'
        warnings = warnings_of(GOOD.replace("</details>", "</details>" + table))
        self.assertIn("1 table(s) have no header cells", warnings)
        self.assertIn("1 table(s) merge cells", warnings)

    def test_dates(self):
        graph = json.loads(json.dumps(GRAPH))
        article = graph["@graph"][3]
        article.update(datePublished="2999-01-02", dateModified="2999-01-01")
        warnings = warnings_of(GOOD.replace(json.dumps(GRAPH), json.dumps(graph)))
        for expected in ("datePublished 2999-01-02 is in the future", "earlier than its datePublished",
                         "date 2999-01-01 isn't shown on the page"):
            self.assertIn(expected, warnings)
        article.update(datePublished="1 Nov 2026", dateModified="2026-11-01")
        self.assertIn("isn't an ISO 8601 date", warnings_of(GOOD.replace(json.dumps(GRAPH), json.dumps(graph))))

    def test_sitemap_lastmod_must_match(self):
        self.assertIn("sitemap lastmod 2025-01-01 doesn't match", warnings_of(GOOD, lastmod="2025-01-01"))
        self.assertEqual(audit(GOOD, lastmod="2026-10-31T23:00:00Z")["warnings"], [])

    def test_brand_facts(self):
        aligned = {"organization": {"name": "Example Studio", "url": "https://example.com", "telephone": ""},
                   "people": [{"name": "Ana Lopez", "sameAs": ["https://www.linkedin.com/in/ana-lopez-example/"]}]}
        self.assertEqual(audit(GOOD, facts=aligned)["warnings"], [])
        drifted = {"organization": {"name": "Example Studios", "sameAs": ["https://www.linkedin.com/company/example"]},
                   "people": [{"name": "Ana Lopez", "jobTitle": "[role]"}]}
        warnings = warnings_of(GOOD, facts=drifted)
        for expected in ("Organization.name is 'Example Studio', not 'Example Studios'",
                         "Organization.sameAs lacks 1 profile(s)", "the name 'Example Studios' isn't on the page"):
            self.assertIn(expected, warnings)
        self.assertNotIn("jobTitle", warnings)  # placeholders are skipped


class RobotsTest(unittest.TestCase):
    ROBOTS = """# comment
User-agent: *
Disallow: /private/
Allow: /private/public-report.html

User-agent: GPTBot
Disallow: /

User-agent: Googlebot
User-agent: bingbot
Disallow: /*.pdf$

Sitemap: https://example.com/sitemap.xml
"""

    def test_groups_and_longest_match(self):
        groups, sitemaps = parse_robots(self.ROBOTS)
        self.assertEqual(sitemaps, ["https://example.com/sitemap.xml"])
        cases = [("PerplexityBot", "/", True), ("PerplexityBot", "/private/x", False),
                 ("PerplexityBot", "/private/public-report.html", True), ("GPTBot", "/blog/", False),
                 ("Googlebot", "/files/a.pdf", False), ("Googlebot", "/files/a.pdf?v=2", True),
                 ("Googlebot", "/private/x", True), ("Bingbot", "/a.pdf", False)]
        for agent, path, expected in cases:
            self.assertEqual(allowed(groups, agent, path), expected, f"{agent} {path}")

    def test_no_rules_allows_everything(self):
        self.assertTrue(allowed([], "GPTBot", "/anything"))
        groups, _ = parse_robots("User-agent: *\nDisallow:\n")
        self.assertTrue(allowed(groups, "ClaudeBot", "/"))


class SitemapTest(unittest.TestCase):
    def test_parse(self):
        xml = """<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
        <url><loc>https://example.com/a?x=1&amp;y=2</loc><lastmod>2026-11-01</lastmod></url>
        <url><loc> https://example.com/b </loc></url></urlset>"""
        self.assertEqual(parse_sitemap(xml), ([("https://example.com/a?x=1&y=2", "2026-11-01"),
                                               ("https://example.com/b", None)], []))
        index = "<sitemapindex><sitemap><loc>https://example.com/s1.xml</loc></sitemap></sitemapindex>"
        self.assertEqual(parse_sitemap(index), ([], ["https://example.com/s1.xml"]))

    def test_freshness(self):
        today = date(2026, 11, 24)
        mixed = [("https://example.com/old", "2020-01-01"), ("https://example.com/none", None),
                 ("https://example.com/next", "2999-01-01"), ("https://example.com/odd", "yesterday"),
                 ("https://example.com/new", "2026-11-20")]
        warnings, stale = sitemap_warnings(mixed, today, 365)
        joined = "\n".join(warnings)
        for expected in ("1 of 5 URLs have no lastmod", "1 lastmod values are in the future",
                         "1 lastmod values aren't ISO 8601"):
            self.assertIn(expected, joined)
        self.assertEqual(stale, [(date(2020, 1, 1), "https://example.com/old")])
        stamped = [(f"https://example.com/{i}", "2026-11-24T03:00:00Z") for i in range(9)] + [mixed[-1]]
        self.assertIn("9 of 10 URLs share lastmod", "\n".join(sitemap_warnings(stamped, today, 365)[0]))

    def test_a_built_sitemap_file(self):
        xml = "<urlset><url><loc>https://example.com/geo/</loc><lastmod>2026-11-01</lastmod></url></urlset>"
        with tempfile.TemporaryDirectory() as folder:
            plain, packed = Path(folder, "sitemap.xml"), Path(folder, "sitemap.xml.gz")
            plain.write_text(xml, encoding="utf-8")
            packed.write_bytes(gzip.compress(xml.encode()))
            for path in (plain, packed):
                with contextlib.redirect_stdout(io.StringIO()):
                    failed, lastmods = report_sitemap(str(path), "test", 365)
                self.assertEqual((failed, lastmods), (False, {("https", "example.com", "/geo", ""): "2026-11-01"}))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertTrue(report_sitemap(str(Path(folder, "missing.xml")), "test", 365)[0])


class AssetsTest(unittest.TestCase):
    def test_the_worked_example_is_clean(self):
        result = audit((ASSETS / "example-nexus-labs.html").read_text(encoding="utf-8"))
        self.assertEqual((result["blockers"], result["warnings"]), ([], []))

    def test_the_template_has_no_blockers(self):
        result = audit((ASSETS / "three-tier-template.html").read_text(encoding="utf-8"))
        self.assertEqual(result["blockers"], [])


if __name__ == "__main__":
    unittest.main(verbosity=1)

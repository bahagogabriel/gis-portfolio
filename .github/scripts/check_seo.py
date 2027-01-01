#!/usr/bin/env python3
"""Validate built sitemap, canonical URLs, social cards and identity JSON-LD."""
import json
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path("_site")
ORIGIN = "https://bahagogabriel.com"
PUBLIC = [ROOT / x for x in ("index.html", "about.html", "resume.html", "portfolio.html", "tools.html")]
PUBLIC += sorted((ROOT / "projects").glob("*.html"))
assert len(PUBLIC) >= 12, f"Missing original site pages: {len(PUBLIC)}"

robots = (ROOT / "robots.txt").read_text()
assert "User-agent: *" in robots and "Allow: /" in robots
assert f"Sitemap: {ORIGIN}/sitemap.xml" in robots
assert "Disallow: /" not in robots

sitemap = ET.fromstring((ROOT / "sitemap.xml").read_text().lstrip())
ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
assert sitemap.tag == ns + "urlset"
locs = [node.text for node in sitemap.iter(ns + "loc")]
expected = {ORIGIN + ("/" if p.name == "index.html" else "/" + p.relative_to(ROOT).as_posix()) for p in PUBLIC}
expected.add(ORIGIN + "/petroscreen/")
expected.add(ORIGIN + "/notes/")
NOTE_PAGES = sorted((ROOT / "notes").glob("*/index.html"))
assert len(NOTE_PAGES) == len(list(Path("_notes").glob("*.md"))) and len(NOTE_PAGES) >= 3
expected.update(ORIGIN + "/" + p.parent.relative_to(ROOT).as_posix() + "/" for p in NOTE_PAGES)
assert len(locs) == len(set(locs)) == len(expected), (locs, expected)
assert set(locs) == expected, f"Sitemap mismatch: missing {expected-set(locs)}, extra {set(locs)-expected}"
assert all(u.startswith(ORIGIN+"/") for u in locs)

class SEOPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = []
        self.links = []
        self.jsonld = []
        self._inside_jsonld = False
        self._chunks = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta":
            self.meta.append(attrs)
        elif tag == "link":
            self.links.append(attrs)
        elif tag == "script" and attrs.get("type") == "application/ld+json":
            self._inside_jsonld = True
            self._chunks = []
    def handle_data(self, data):
        if self._inside_jsonld:
            self._chunks.append(data)
    def handle_endtag(self, tag):
        if tag == "script" and self._inside_jsonld:
            self.jsonld.append(json.loads("".join(self._chunks)))
            self._inside_jsonld = False
            self._chunks = []
    def one_meta(self, key, value):
        matches = [x["content"] for x in self.meta if x.get(key) == value]
        assert len(matches) == 1, (key, value, matches)
        return matches[0]

def all_graph_items(page):
    out=[]
    for doc in page.jsonld:
        assert doc.get("@context") == "https://schema.org"
        out.extend(doc.get("@graph", [doc]))
    return out

for path in PUBLIC:
    doc = SEOPage()
    doc.feed(path.read_text())
    canonical = ORIGIN + ("/" if path.name == "index.html" else "/" + path.relative_to(ROOT).as_posix())
    links = [x.get("href") for x in doc.links if x.get("rel") == "canonical"]
    assert links == [canonical], (path, links, canonical)
    assert doc.one_meta("property", "og:url") == canonical
    assert doc.one_meta("property", "og:site_name") == "Samuel Bahago Gabriel"
    assert doc.one_meta("property", "og:title").strip()
    assert len(doc.one_meta("property", "og:description")) >= 45
    assert doc.one_meta("name", "twitter:title").strip()
    assert doc.one_meta("name", "twitter:description").strip()
    assert doc.one_meta("name", "twitter:card") in ("summary", "summary_large_image")
    img = doc.one_meta("property", "og:image")
    assert img == doc.one_meta("name", "twitter:image")
    permitted_original = ORIGIN + "/petroscreen/data/landcover_overview.webp"
    assert img.startswith(ORIGIN + "/assets/") or (path.name == "petroscreen-ng.html" and img == permitted_original), (path, img)
    assert not img.lower().endswith(".svg"), f"Social image may not be widely supported: {img}"
    asset = ROOT / unquote(urlsplit(img).path).lstrip("/")
    assert asset.is_file(), f"Missing OG image {img}"
    nodes = all_graph_items(doc)
    if path.name == "index.html":
        assert {"WebSite", "Person"}.issubset({x["@type"] for x in nodes})
    if path.name == "tools.html":
        assert doc.one_meta("property", "og:description").startswith("Interactive geospatial")
    if path.name == "about.html":
        assert {"ProfilePage", "Person"}.issubset({x["@type"] for x in nodes})
    if path.parent.name == "projects":
        assert len(nodes) == 1 and nodes[0]["@type"] == "CreativeWork"
        assert nodes[0]["url"] == canonical
        assert nodes[0]["creator"]["@id"] == ORIGIN + "/about.html#person"
    for obj in nodes:
        if obj["@type"] == "Person":
            assert obj["name"] == "Samuel Bahago Gabriel"
            assert obj["jobTitle"] == "Geospatial Analyst"
            assert obj["url"] == ORIGIN + "/about.html"
            assert "https://github.com/bahagogabriel" in obj["sameAs"]
            assert "https://www.linkedin.com/in/bahagogabriel" in obj["sameAs"]
for path in [ROOT / "notes/index.html"] + NOTE_PAGES:
    doc = SEOPage()
    doc.feed(path.read_text())
    canonical = ORIGIN + "/" + path.parent.relative_to(ROOT).as_posix() + "/"
    assert [x.get("href") for x in doc.links if x.get("rel") == "canonical"] == [canonical]
    assert doc.one_meta("property", "og:url") == canonical
    assert doc.one_meta("property", "og:title")
    img = doc.one_meta("property", "og:image")
    assert ROOT.joinpath(urlsplit(img).path.lstrip("/")).is_file()
    assert img.startswith(ORIGIN + "/assets/"), (path, img)
    assert "samuel-portrait" not in img and "confident-portrait" not in img, (path, img)
    assert not img.lower().endswith(".svg"), (path, img)
    assert doc.one_meta("name", "twitter:image") == img
    assert doc.one_meta("property", "og:image:secure_url") == img
    assert doc.one_meta("property", "og:image:alt")
    expected_social = {
        "/notes/": "spatial-notes-social-preview.jpg",
        "/notes/flood-hazard-vs-risk/": "spatial-notes-flood-preview.jpg",
        "/notes/same-rain-different-soil-loss/": "spatial-notes-erosion-preview.jpg",
        "/notes/simple-vs-complex/": "spatial-notes-models-preview.jpg",
        "/notes/gas-flaring-from-space/": "spatial-notes-gas-flaring-preview.jpg",
        "/notes/how-far-should-we-look/": "spatial-notes-buffer-radius-preview.jpg",
        "/notes/three-nigerian-cities-after-dark/": "spatial-notes-nightlights-preview.jpg",
    }.get(urlsplit(canonical).path)
    if expected_social:
        assert img == ORIGIN + "/assets/" + expected_social, (path, img)
        assert doc.one_meta("property", "og:image:width") == "1200"
        assert doc.one_meta("property", "og:image:height") == "630"
        assert doc.one_meta("property", "og:image:type") == "image/jpeg"
        assert ROOT.joinpath("assets", expected_social).read_bytes().startswith(b"\xff\xd8")
    if path in NOTE_PAGES:
        assert any(x.get("@type") == "Article" for x in all_graph_items(doc))
print(f"SEO QA PASS: robots, dynamic {len(locs)}-URL sitemap, {len(PUBLIC)} canonicals, social cards, and identity JSON-LD.")

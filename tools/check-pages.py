"""Check a Cloudflare Pages build locally, including translated routes and enquiry links."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit
from urllib.robotparser import RobotFileParser

site = Path(sys.argv[1])
base = "https://layola-coaching-centre.pages.dev/"
routes = {
    urlsplit(item.text).path
    for item in ET.parse(site / "sitemap.xml").findall(".//{*}loc")
}
assert len(routes) == 28
robots = RobotFileParser()
robots.parse((site / "robots.txt").read_text().splitlines())
assert robots.site_maps() == [base + "sitemap.xml"]
assert 'name="robots" content="noindex"' in (site / "404.html").read_text()
assert "/404" not in routes
pages = {}


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids = set()
        self.options = set()
        self.links = []
        self.forms = self.required = self.h1 = self.theme_buttons = 0
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, attrs["id"]
            self.ids.add(attrs["id"])
        if tag == "option":
            self.options.add(attrs["value"])
        if tag == "img":
            assert "alt" in attrs
        if tag == "h1":
            self.h1 += 1
        if tag == "form":
            self.forms += 1
        if tag == "button" and "theme-toggle" in attrs.get("class", "").split():
            self.theme_buttons += 1
            assert attrs.get("type") == "button"
            assert attrs.get("aria-pressed") in ("true", "false")
            assert all(attrs.get(k) for k in ("aria-label", "data-light", "data-dark"))
        if "required" in attrs:
            self.required += 1
        for key in ["src", "href"]:
            if key in attrs:
                self.links.append(attrs[key])


for route in sorted(routes):
    path = route.lstrip("/")
    file = site / (path + "index.html" if route.endswith("/") else path + ".html")
    source = file.read_text()
    assert all(
        robots.can_fetch(agent, base + path) for agent in ("Googlebot", "OAI-SearchBot")
    )
    assert "noindex" not in source.lower()
    if route == "/":
        assert re.search(
            r'<meta name="google-site-verification" content="[^"]+">', source
        )
    page = pages[route] = Page(source)
    assert page.h1 == 1 and "YOUR-DOMAIN" not in source, route
    assert page.theme_buttons == 1, route
    assert source.index("assets/theme.js") < source.index("assets/style.css"), route
    assert f'rel="canonical" href="{base}{path}"' in source
    assert f'hreflang="te" href="{base}te/{path.removeprefix("te/")}"' in source
    assert f'hreflang="en" href="{base}{path.removeprefix("te/")}"' in source
    assert (page.forms, page.required) == (
        (1, 3) if route.endswith("/admissions") else (0, 0)
    )
    data = json.loads(re.search(r'ld\+json">(.*?)</script>', source, re.DOTALL)[1])
    (centre,) = (n for n in data["@graph"] if n.get("@id") == base + "#org")
    assert centre["telephone"] == "+919849740548"
    assert "Godavarikhani" in centre["address"]["streetAddress"]
    assert centre["hasMap"] in page.links and centre["hasMap"] in centre["sameAs"]
    assert "0x43feb2c8c2bfd828" in centre["hasMap"]
    assert len(centre["openingHoursSpecification"]["dayOfWeek"]) == 7
    assert data["@graph"][0]["url"] == base + path
    assert data["@graph"][0]["inLanguage"] == ("te" if path.startswith("te/") else "en")
    for node in data["@graph"]:
        if node["@type"] == "Course":
            assert node["provider"]["@id"] == centre["@id"]
            page.links.append(node["url"])
        if node["@type"] == "FAQPage":
            for q in node["mainEntity"]:
                assert q["name"] in source and q["acceptedAnswer"]["text"] in source, (
                    route
                )
    if route.endswith("/courses"):
        assert source.count('class="link fees"') == 13
    for item in page.links:
        if item.startswith("https://wa.me/"):
            url = urlsplit(item)
            assert url.path == "/919849740548"
            message = parse_qs(url.query)["text"][0]
            assert ("ఫీజులు" if route.startswith("/te/") else "fees") in message
for route, page in pages.items():
    for item in page.links:
        url = urlsplit(urljoin(urljoin(base, route), item))
        if url.netloc != urlsplit(base).netloc:
            continue
        if url.path in pages:
            target = pages[url.path]
            assert not url.fragment or url.fragment in target.ids | target.options, (
                route,
                item,
            )
        else:
            assert (site / url.path.lstrip("/")).is_file(), (route, item)
print(
    "Verified theme controls, navigation, assets, forms, WhatsApp links, FAQ schema and language links across 28 pages."
)

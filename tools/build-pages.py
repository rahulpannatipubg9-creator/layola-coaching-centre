"""Run from the repository root with a new output directory as the argument."""

import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)
domain = "https://layola-coaching-centre.pages.dev"
pages = list(Path(".").glob("*.html")) + list(Path("te").glob("*.html"))
assert len(pages) == 28
urls = set()
for f in pages + [Path(x) for x in ("llms.txt", "robots.txt", "sitemap.xml")]:
    s = f.read_text()
    s = re.sub(r"(https://[\w.-]+.pages.dev/(?:te/)?[\w-]+)\.html", r"\1", s)
    s = re.sub(
        r'href="((?:te/|\.\./)?)([\w-]+)\.html(?=[#"])',
        lambda m: 'href="' + (m[1] or "./") + (m[2] if m[2] != "index" else ""),
        s,
    )
    assert "YOUR-DOMAIN" not in s
    if f in pages:
        for data in re.findall(r'ld\+json">(.*?)</script>', s):
            json.loads(data)
        urls.add(re.search(r'rel="canonical" href="([^"]+)"', s)[1])
    (out / f).parent.mkdir(exist_ok=True)
    (out / f).write_text(s)
assert len(urls) == 28 and urls == {
    e.text for e in ET.parse(out / "sitemap.xml").findall(".//{*}loc")
}
for d in ("assets", "img"):
    for f in Path(d).glob("*"):
        if f.is_file() and not f.name.startswith("."):
            (out / d).mkdir(exist_ok=True)
            shutil.copy(f, out / f)
shutil.copy("favicon.ico", out)
shutil.copy("tools/404.html", out / "404.html")
(out / "_headers").write_text(
    "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
)
print("Validated", len(urls), "URLs")

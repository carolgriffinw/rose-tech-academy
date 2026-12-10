import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree


class PageMetadata(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.canonicals = []
        self.noindex = False
        self.feed(page.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonicals.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name", "").lower() in {"robots", "googlebot"}:
            directives = re.split(r"[\s,]+", attrs.get("content", "").lower())
            self.noindex |= "noindex" in directives or "none" in directives


root = Path(__file__).resolve().parents[2]
origin = "https://" + (root / "CNAME").read_text(encoding="utf-8").strip()
expected = set()
errors = []
for page in sorted(root.glob("*.html")):
    if re.fullmatch(r"google[0-9a-f]+\.html", page.name):
        continue
    metadata = PageMetadata(page)
    if metadata.noindex:
        continue
    url = origin + ("/" if page.name == "index.html" else "/" + page.name)
    expected.add(url)
    if metadata.canonicals != [url]:
        errors.append(f"{page.name}: expected one canonical URL, {url}")

namespace = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
urlset = ElementTree.parse(root / "sitemap.xml").getroot()
urls = [
    entry.findtext(f"{namespace}loc", "").strip()
    for entry in urlset.findall(f"{namespace}url")
]
listed = set(urls)
if urlset.tag != f"{namespace}urlset" or len(urls) != len(listed):
    errors.append("sitemap.xml must contain a sitemap URL set with no duplicate URLs")
errors.extend(f"Missing from sitemap: {url}" for url in sorted(expected - listed))
errors.extend(f"Unexpected sitemap URL: {url}" for url in sorted(listed - expected))
if errors:
    sys.exit("\n".join(errors))

print(f"Verified {len(urls)} sitemap URLs and their canonical pages.")

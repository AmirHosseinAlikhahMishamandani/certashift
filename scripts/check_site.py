"""Validate the static site navigation, local assets, IDs, external links, and scope labels."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "website"
PAGES = ("index.html", "platform.html", "engineering.html", "docs.html")
REPO = "https://github.com/AmirHosseinAlikhahMishamandani/certashift/blob/main/"

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.h1 = 0
        self.active = 0
        self.lang = False
        self.main = False

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if tag == "html":
            self.lang = attrs.get("lang") == "en"
        if tag == "main":
            self.main = True
        if tag == "h1":
            self.h1 += 1
        if "id" in attrs:
            assert attrs["id"] not in self.ids, f"duplicate ID {attrs['id']}"
            self.ids.add(attrs["id"])
        if attrs.get("aria-current") == "page":
            self.active += 1
        for attr in ("href", "src"):
            if attr in attrs:
                self.links.append(attrs[attr])

def main():
    pages = {}
    for filename in PAGES:
        content = (SITE / filename).read_text(encoding="utf-8")
        node = Page()
        node.feed(content)
        node.close()
        assert node.h1 == 1 and node.active == 1 and node.lang and node.main and "main" in node.ids, filename
        assert "Pre-alpha" in content and "No production certification" in content, filename
        pages[filename] = node
    for filename, node in pages.items():
        for target in node.links:
            parts = urlsplit(target)
            if target.startswith(REPO):
                assert (ROOT / parts.path.split("/blob/main/", 1)[1]).is_file(), target
                continue
            if parts.scheme or parts.netloc:
                assert parts.scheme == "https" and parts.netloc == "github.com", target
                continue
            assert not parts.path.startswith("/"), f"must work at project URL: {target}"
            dest = SITE / (parts.path or filename)
            assert dest.resolve().is_relative_to(SITE.resolve()) and dest.is_file(), target
            if parts.fragment:
                assert dest.name in pages and parts.fragment in pages[dest.name].ids, target
    assert "¥10,000" in (SITE / "index.html").read_text()
    assert "¥9,000" in (SITE / "index.html").read_text()
    assert "¥8,000" in (SITE / "index.html").read_text()
    assert "design target, not results" in (SITE / "platform.html").read_text()
    print(f"Validated {len(pages)} pages, navigation, local assets and repository document targets")
    return 0

if __name__ == "__main__":
    sys.exit(main())

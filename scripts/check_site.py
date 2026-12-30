"""Check a local Jekyll build without contacting external websites."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Homepage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.errors = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        anchor = attributes.get("id")
        if anchor:
            if anchor in self.ids:
                self.errors.append(f"Duplicate id: {anchor}")
            self.ids.add(anchor)
        for key in ("href", "src"):
            if key in attributes:
                self.links.add(attributes[key] or "")


def check(root):
    html = (root / "index.html").read_text(encoding="utf-8")
    page = Homepage()
    page.feed(html)
    page.close()
    for anchor in ("about-me", "anomaly-detection", "clustering", "robust-learning"):
        if anchor not in page.ids:
            page.errors.append(f"Missing section: {anchor}")
    for value in sorted(page.links):
        url = urlsplit(value)
        if url.scheme or url.netloc:
            continue
        if not value:
            page.errors.append("Empty link or asset path")
        elif url.path in ("", "/", "/index.html"):
            if url.fragment and unquote(url.fragment) not in page.ids:
                page.errors.append(f"Missing anchor: {value}")
        elif not (root / unquote(url.path).lstrip("/")).exists():
            page.errors.append(f"Missing file: {value}")
    return page.errors


if __name__ == "__main__":
    site = Path(__file__).resolve().parents[1] / "_site"
    if not (site / "index.html").is_file():
        raise SystemExit("Run 'bundle exec jekyll build' first.")
    errors = check(site)
    if errors:
        raise SystemExit("\n".join(errors))
    print("Homepage sections, anchors and local files passed.")

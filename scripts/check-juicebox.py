#!/usr/bin/env python3
"""Check the canonical JuiceBox routes and links from a built Jekyll site."""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

BASE = "https://mcsoftware.dev"
PAGES = {
    "/juicebox/": "juicebox/index.html",
    "/juicebox/privacy.html": "juicebox/privacy.html",
    "/juicebox/terms.html": "juicebox/terms.html",
}


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.ids = set()
        self.canonical = []
        self.social_urls = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        for key in ("href", "src"):
            if values.get(key):
                self.links.append(values[key])
        if tag == "link" and values.get("rel") == "canonical":
            self.canonical.append(values.get("href"))
        if tag == "meta" and values.get("property") in ("og:url", "og:image"):
            self.social_urls.append(values.get("content"))


def check(root):
    pages = {}
    for path, filename in PAGES.items():
        source = (root / filename).read_text()
        assert "juicebox.mcsoftware.dev" not in source, filename
        page = Page(source)
        assert page.canonical == [BASE + path], (path, page.canonical)
        assert "mailto:matteo@mcsoftware.dev" in page.links, path
        assert "imagebox.png" in page.links, path
        pages[path] = page

    for path, page in pages.items():
        for target in page.links + page.social_urls:
            url = urlsplit(urljoin(BASE + path, target))
            if url.netloc != urlsplit(BASE).netloc:
                continue
            assert url.path.startswith("/juicebox/"), (path, target)
            local = root / url.path[1:]
            if url.path.endswith("/"):
                local = local / "index.html"
            assert local.is_file(), (path, target)
            if url.fragment:
                linked = pages.get(url.path) or Page(local.read_text())
                assert url.fragment in linked.ids, (path, target)

    landing = pages["/juicebox/"]
    assert "support" in landing.ids
    assert "https://apps.apple.com/app/apple-store/id6754861521" in landing.links
    assert {"privacy.html", "terms.html"} <= set(landing.links)
    assert (root / "juicebox/imagebox.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    home = Page((root / "index.html").read_text())
    assert "/juicebox/" in home.links, "Missing JuiceBox portfolio link"
    assert "/juicebox/imagebox.png" in home.links, "Missing JuiceBox portfolio icon"
    assert "juicebox" in home.ids, "Missing JuiceBox portfolio card"
    print("JuiceBox: canonical routes, portfolio card, assets, links and support verified.")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else "_site"))

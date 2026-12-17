# Copyright 2026 Jordan Forge
# SPDX-License-Identifier: Apache-2.0
"""Smoke-test generated pages, links and the active demonstration bundle."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import sys

from build import ROOT, discover, discover_journeys


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.canonical = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag in ("a", "link") and "href" in a:
            self.links.append(a["href"])
        if tag == "script" and "src" in a:
            self.links.append(a["src"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]


def check(root):
    pages = {p: Page(p) for p in root.rglob("*.html")}
    assert pages, "No generated pages"
    errors = []
    for path, page in pages.items():
        if not page.canonical:
            errors.append(f"{path}: no canonical URL")
            continue
        if len(page.ids) != len(set(page.ids)):
            errors.append(f"{path}: duplicate ID")
        # Canonicals may use a project subdirectory or a custom domain.
        base = pages[root / "index.html"].canonical
        for link in page.links:
            dest = urljoin(page.canonical, link)
            if not dest.startswith(base):
                continue
            tail = urlsplit(dest[len(base):])
            target = root / unquote(tail.path)
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                errors.append(f"{path.relative_to(root)}: missing {link}")
            elif tail.fragment and target in pages and unquote(tail.fragment) not in pages[target].ids:
                errors.append(f"{path.relative_to(root)}: missing fragment {link}")
    assert not errors, "\n".join(errors)

    profiles, _ = discover()
    journeys = discover_journeys(profiles)
    active = [j for j in journeys if j.has_demo]
    assert len(active) == 1
    demo = active[0]
    expected = [d for p in demo.profiles for d in p.docs if d.source.stem in ("profile", "sources")]
    bundle = (root / "demo/fallback-prompt.txt").read_text(encoding="utf-8")
    short = (root / "demo/demo-prompt.txt").read_text(encoding="utf-8")
    assert bundle.count("===== BEGIN ") == len(expected)
    for d in expected:
        assert f"===== BEGIN {d.repo_path} " in bundle
        assert d.source.read_text(encoding="utf-8").strip() in bundle
        assert d.url in short
    demo_text = (root / "demo/profiles.txt").read_text(encoding="utf-8")
    full_text = (root / "llms-full.txt").read_text(encoding="utf-8")
    assert "https://" in short and "demo/profiles.txt" in short, "The short prompt must point to the plain-text bundle"
    assert demo_text.count("===== BEGIN ") == len(expected)
    for d in expected:
        assert d.source.read_text(encoding="utf-8").strip() in demo_text
    for p in profiles:
        for d in p.docs:
            assert d.source.read_text(encoding="utf-8").strip() in full_text, f"Missing from llms-full.txt: {d.repo_path}"
    for p in profiles:
        for d in p.docs:
            assert (root / d.raw_url).read_bytes() == d.source.read_bytes(), f"Changed published Markdown: {d.repo_path}"
    for j in journeys:
        path = root / j.url / "index.html"
        assert path in pages
        if not j.has_demo:
            assert "Future illustration" in path.read_text(encoding="utf-8")
            assert "Experience the AI-guided mining journey</a>" not in path.read_text(encoding="utf-8")
    demo_page = (root / "demo/index.html").read_text(encoding="utf-8")
    assert demo_page.index('data-copy="full-prompt"') < demo_page.index('data-copy="short-prompt"')
    for required in ('full-prompt', 'short-prompt'):
        assert required in pages[root / "demo/index.html"].ids
    print(f"Checked {len(pages)} HTML pages, internal links and fragments, unchanged profile Markdown, journey status and selected prompt content.")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site").resolve())

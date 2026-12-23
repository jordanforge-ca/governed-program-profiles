# Copyright 2026 Jordan Forge
# SPDX-License-Identifier: Apache-2.0
"""Smoke-test generated pages, links and the active demonstration bundle."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import html
import re
import sys

from build import PASTE_LIMIT, ROOT, change_url, discover, discover_journeys, discover_exercises, situations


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
        if tag in ("script", "img") and "src" in a:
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
    cases = [(exercise, change) for exercise in discover_exercises(demo, profiles)
             for change in [""] + [label for label, _ in situations(exercise, "What changes?")]]
    for exercise, change in cases:
        folder = root / change_url(exercise, change)
        bundle = (folder / "fallback-prompt.txt").read_text(encoding="utf-8")
        short = (folder / "demo-prompt.txt").read_text(encoding="utf-8")
        expected = [d for p in exercise.profiles for d in p.docs if d.source.stem in ("profile", "sources")]
        paths = [d.repo_path for d in expected]
        assert re.findall(r"^===== BEGIN (\S+) ", bundle, re.M) == paths
        assert re.findall(r"^===== END (\S+) ", bundle, re.M) == paths
        for d in expected:
            assert d.source.read_text(encoding="utf-8").strip() in bundle
            assert d.url in short
        for p in profiles:
            if p not in exercise.profiles:
                assert p.url not in short
        for prompt in (short, bundle):
            for label, answer in situations(exercise, "What changes?"):
                assert (label in prompt) == (label == change), (folder, label)
                assert answer not in prompt
            assert not re.search(r"XP[0-9]{2}|evaluation-(questions|protocol)|## What changes", prompt)
        demo_path = folder / "index.html"
        content = demo_path.read_text(encoding="utf-8")
        for ident, prompt in (("full-prompt", bundle), ("short-prompt", short)):
            manual = re.search(rf'<pre [^>]*id="{ident}"[^>]*>(.*?)</pre>', content, re.S)
            assert manual and html.unescape(manual[1]) == prompt, folder
        downloads = [link for link in pages[demo_path].links if link.startswith("part-")]
        ranges = re.findall(r'data-part="(\d+)" data-start="(\d+)" data-end="(\d+)"', content)
        offset = 0
        for i, (name, bounds) in enumerate(zip(downloads, ranges, strict=True), 1):
            part = (folder / name).read_text(encoding="utf-8")
            assert name == f"part-{i}.txt" and 0 < len(part) <= PASTE_LIMIT
            assert tuple(map(int, bounds)) == (i, offset, offset + len(part))
            assert bundle[offset:offset + len(part)] == part
            offset += len(part)
        assert offset == len(bundle)
        assert content.index('data-copy="full-prompt"') < content.index('data-copy="short-prompt"')
        assert {"full-prompt", "short-prompt"}.issubset(pages[demo_path].ids)
    for p in profiles:
        for d in p.docs:
            assert (root / d.raw_url).read_bytes() == d.source.read_bytes(), f"Changed published Markdown: {d.repo_path}"
    for j in journeys:
        path = root / j.url / "index.html"
        assert path in pages
        if not j.has_demo:
            assert "Future illustration" in path.read_text(encoding="utf-8")
            assert 'class="button button-primary"' not in path.read_text(encoding="utf-8")
    print(f"Checked {len(pages)} HTML pages, internal links and fragments, unchanged profile Markdown, journey status and selected prompt content.")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site").resolve())

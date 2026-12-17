#!/usr/bin/env python3
# Copyright 2026 Jordan Forge
# SPDX-License-Identifier: Apache-2.0
"""Build the Governed Program Profiles website from the canonical Markdown.

The Markdown files in ``profiles/`` and ``docs/`` are the only source of
profile content. This script reads them, never writes to them, and produces a
static site in which every page carries its full text as plain HTML (no
JavaScript is needed to read anything).

Usage:
    python site/build.py [--out _site] [--site-url https://example.github.io/repo/]

Only dependency: Python-Markdown (see site/requirements.txt).
"""

from __future__ import annotations

import argparse
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from string import Template

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"
DEFAULT_SITE_URL = "https://profiles.jordanforge.ca/"
REPO_URL = "https://github.com/jordanforge-ca/governed-program-profiles"
REPO_BRANCH = "main"

# Order and short labels for documents that sit beside a profile.
COMPANION_ORDER = [
    ("profile", "Profile"),
    ("sources", "Sources"),
    ("open-questions", "Open questions"),
    ("future-capabilities", "Future capabilities (Proposed)"),
    ("evaluation-questions", "AI evaluation questions"),
    ("evaluation-protocol", "AI evaluation protocol"),
]

FRONT_MATTER_LABELS = {
    "profile_id": "Profile identifier",
    "title": "Program",
    "profile_version": "Profile version",
    "profile_status": "Profile status",
    "companion_to": "Companion to",
    "companion_version": "Companion version",
    "companion_status": "Companion status",
    "jurisdiction": "Jurisdiction",
    "accountable_authority": "Accountable authority",
    "publisher": "Publisher of this profile",
    "sources_checked": "Sources checked",
    "next_review_due": "Next review due",
    "sources": "Sources",
    "companion": "Future capabilities companion",
    "open_questions": "Open questions",
}
DATE_KEYS = {"sources_checked", "next_review_due"}
FILE_KEYS = {"sources", "companion", "open_questions", "companion_to"}

# Identifiers such as NOW-F01, NOW-CH01, REL-05, S22, Q19, FC-02 and D14.
ID_RE = r"[A-Z]{1,4}(?:-[A-Z]{0,3})?\d{2}"
ID_FULL = re.compile(rf"^{ID_RE}$")
URL_RE = r"https?://[^\s<>\"']+"
TOKEN_RE = re.compile(rf"(?P<url>{URL_RE})|(?P<id>\b{ID_RE}\b)")
SKIP_TAGS = {"a", "code", "pre", "h1", "h2", "h3", "h4", "h5", "h6", "script", "style", "title"}


# --------------------------------------------------------------------------
# Small helpers


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def human_date(value: str) -> str:
    try:
        d = date.fromisoformat(value.strip())
    except ValueError:
        return value
    return f"{d.day} {d.strftime('%B %Y')}"


def humanize(key: str) -> str:
    return FRONT_MATTER_LABELS.get(key, key.replace("_", " ").capitalize())


def status_label(value: str) -> str:
    return value.replace("-", " ").capitalize()


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    """Split simple ``key: value`` YAML front matter from Markdown."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith((" ", "#")):
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, text[end + 5 :]


def git_last_change(path: Path) -> dict[str, str] | None:
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%H|%cs|%s", "--", str(path.relative_to(ROOT))],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    if not out:
        return None
    sha, day, subject = out.split("|", 2)
    return {"sha": sha, "short": sha[:7], "date": day, "subject": subject}


def rel_url(from_url: str, to_url: str) -> str:
    """Relative link between two site URLs (both relative to the site root)."""
    frag = ""
    if "#" in to_url:
        to_url, frag = to_url.split("#", 1)
        frag = "#" + frag
    from_dir = from_url if from_url.endswith("/") or from_url == "" else posixpath.dirname(from_url) + "/"
    if to_url == from_url and frag:
        return frag
    target = to_url or "."
    rel = posixpath.relpath(target, from_dir or ".")
    if to_url.endswith("/") or to_url == "":
        rel = "./" if rel == "." else rel + "/"
    return rel + frag


# --------------------------------------------------------------------------
# Document model


@dataclass
class Doc:
    source: Path              # canonical Markdown file
    url: str                  # site URL relative to root, e.g. "profiles/x/sources/"
    scope: str                # identifier scope (profile id or "docs")
    meta: dict[str, str]
    body_md: str
    title: str = ""
    html: str = ""
    toc: list[tuple[str, str]] = field(default_factory=list)
    ids: list[str] = field(default_factory=list)
    kind: str = "companion"   # "profile", "companion" or "doc"
    profile: "Profile | None" = None

    @property
    def repo_path(self) -> str:
        return self.source.relative_to(ROOT).as_posix()

    @property
    def raw_url(self) -> str:
        return self.repo_path  # raw Markdown is copied to the same path on the site


@dataclass
class Profile:
    pid: str
    folder: Path
    meta: dict[str, str]
    main: Doc
    docs: list[Doc] = field(default_factory=list)

    @property
    def url(self) -> str:
        return f"profiles/{self.pid}/"


# --------------------------------------------------------------------------
# Markdown rendering


def render_markdown(md_text: str) -> tuple[str, list[tuple[str, str]], str]:
    md = markdown.Markdown(
        extensions=["tables", "toc", "fenced_code", "sane_lists", "attr_list"],
        extension_configs={"toc": {"permalink": "#", "permalink_title": "Link to this section", "toc_depth": "2-3"}},
    )
    body = md.convert(md_text)
    # Pull the first H1 out so the page template can present it.
    title = ""
    m = re.search(r"<h1[^>]*>(.*?)</h1>\s*", body, re.S)
    if m:
        title = re.sub(r"<a class=\"headerlink\".*?</a>", "", m.group(1)).strip()
        body = body[: m.start()] + body[m.end():]
    flat: list[tuple[str, str]] = []
    for t in md.toc_tokens:
        if t["level"] == 1:
            flat.extend((c["id"], c["name"]) for c in t["children"] if c["level"] == 2)
        elif t["level"] == 2:
            flat.append((t["id"], t["name"]))
    return body, flat, title


def add_anchors(body: str) -> tuple[str, list[str]]:
    """Give identifier rows and identifier headings stable fragment IDs."""
    ids: list[str] = []

    def row(m: re.Match) -> str:
        ident = m.group(2)
        ids.append(ident)
        return (f'<tr id="{ident}">{m.group(1)}<td><a class="idref" href="#{ident}" '
                f'title="Link to {ident}">{ident}</a></td>')

    body = re.sub(rf"<tr>(\s*)<td>({ID_RE})</td>", row, body)

    def heading(m: re.Match) -> str:
        level, ident, rest = m.group(1), m.group(3), m.group(4)
        ids.append(ident)
        rest = re.sub(r'href="#[^"]*" title="Link to this section"', f'href="#{ident}" title="Link to this section"', rest)
        return f'<h{level} id="{ident}">{ident}{rest}'

    body = re.sub(rf'<h([2-4]) id="([^"]+)">({ID_RE})(\..*?</h\1>)', heading, body, flags=re.S)
    return body, ids


def wrap_tables(body: str) -> str:
    """Make wide tables scroll inside a labelled, keyboard-focusable region."""
    out, last_heading, pos = [], "Table", 0
    used: dict[str, int] = {}
    pattern = re.compile(r"<h[2-4][^>]*>(.*?)</h[2-4]>|<table>(.*?)</table>", re.S)
    for m in pattern.finditer(body):
        out.append(body[pos:m.start()])
        if m.group(1) is not None:
            last_heading = re.sub(r"<[^>]+>|#", "", m.group(1)).strip()
            out.append(m.group(0))
        else:
            label = html.unescape(last_heading)
            used[label] = used.get(label, 0) + 1
            if used[label] > 1:
                label = f"{label}, table {used[label]}"
            out.append(f'<div class="table-wrap" role="region" aria-label="{esc(label)} (table)" tabindex="0">'
                       f"<table>{m.group(2)}</table></div>")
        pos = m.end()
    out.append(body[pos:])
    return "".join(out)


def rewrite_links(doc: Doc, body: str, md_index: dict[str, Doc]) -> str:
    """Point links between Markdown files at their HTML pages."""

    def fix(m: re.Match) -> str:
        href = html.unescape(m.group(1))
        if re.match(r"^[a-z]+:|^#|^//", href):
            return m.group(0)
        path, _, frag = href.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(doc.repo_path), path))
        if target in md_index:
            dest = md_index[target].url + (f"#{frag}" if frag else "")
            return f'href="{esc(rel_url(doc.url, dest))}"'
        return f'href="{esc(f"{REPO_URL}/blob/{REPO_BRANCH}/{target}")}"'

    return re.sub(r'href="([^"]+)"', fix, body)


def linkify(body: str, here: Doc, registry: dict[str, dict[str, str]]) -> str:
    """Link bare URLs and known identifiers in text (outside links, code and headings)."""
    scopes = [registry.get(here.scope, {}), registry.get("docs", {})]
    parts = re.split(r"(<[^>]+>)", body)
    stack: list[str] = []
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", part)
            if m:
                closing, tag = m.group(1) == "/", m.group(2).lower()
                if tag in SKIP_TAGS:
                    if closing:
                        if tag in stack:
                            stack.remove(tag)
                    elif not part.endswith("/>"):
                        stack.append(tag)
            continue
        if stack or not part.strip():
            continue

        def sub(m: re.Match) -> str:
            if m.group("url"):
                url = m.group("url")
                trail = ""
                while url and url[-1] in ".,;:)":
                    trail = url[-1] + trail
                    url = url[:-1]
                return f'<a href="{url}">{url}</a>{trail}'
            ident = m.group("id")
            dest = next((scope[ident] for scope in scopes if ident in scope), None)
            if dest is None:  # an identifier defined in exactly one other scope
                found = [s[ident] for s in registry.values() if ident in s]
                dest = found[0] if len(found) == 1 else None
            if dest:
                return f'<a class="idref" href="{esc(rel_url(here.url, dest))}">{ident}</a>'
            return ident

        parts[i] = TOKEN_RE.sub(sub, part)
    return "".join(parts)


# --------------------------------------------------------------------------
# Page templates


def load_template(name: str) -> Template:
    return Template((SITE_DIR / "templates" / name).read_text(encoding="utf-8"))


class Site:
    def __init__(self, out: Path, site_url: str):
        self.out = out
        self.site_url = site_url if site_url.endswith("/") else site_url + "/"
        self.layout = load_template("layout.html")
        self.build_date = date.today().isoformat()
        self.pages: list[str] = []

    def abs_url(self, url: str) -> str:
        return self.site_url + url

    def write(self, url: str, content: str) -> None:
        path = self.out / (url + "index.html" if url.endswith("/") or url == "" else url)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def page(self, url: str, title: str, body: str, description: str, section: str,
             breadcrumbs: list[tuple[str, str]] | None = None, wide: bool = False) -> None:
        r = lambda dest: rel_url(url, dest)  # noqa: E731
        nav_items = [("", "Home", "home"), ("journeys/", "Journeys", "journeys"),
                     ("profiles/", "Program Profiles", "profiles"),
                     ("demo/", "Try the demonstration", "demo"), ("about/", "About", "about")]
        nav = "".join(
            f'<li><a href="{r(u)}"{" aria-current=\"page\"" if s == section else ""}>{esc(label)}</a></li>'
            for u, label, s in nav_items)
        crumbs = ""
        if breadcrumbs:
            items = "".join(f'<li><a href="{r(u)}">{esc(t)}</a></li>' for u, t in breadcrumbs)
            crumbs = f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{items}<li aria-current="page">{esc(title)}</li></ol></nav>'
        full_title = title if url == "" else f"{title} · Governed Program Profiles"
        content = self.layout.substitute(
            title=esc(full_title), description=esc(description), canonical=esc(self.abs_url(url)),
            root=r(""), nav=nav, breadcrumbs=crumbs, body=body, wide=" wide" if wide else "",
            build_date=human_date(self.build_date), repo=REPO_URL,
        )
        self.write(url, content)
        self.pages.append(url)


# --------------------------------------------------------------------------
# Content discovery


def discover() -> tuple[list[Profile], list[Doc]]:
    profiles: list[Profile] = []
    order = {stem: i for i, (stem, _) in enumerate(COMPANION_ORDER)}
    for folder in sorted((ROOT / "profiles").iterdir()):
        main_path = folder / "profile.md"
        if not main_path.is_file():
            continue
        meta, body = parse_front_matter(main_path.read_text(encoding="utf-8"))
        pid = meta.get("profile_id", folder.name)
        main = Doc(main_path, f"profiles/{pid}/", pid, meta, body, kind="profile")
        prof = Profile(pid, folder, meta, main)
        main.profile = prof
        docs = [main]
        for md_path in sorted(folder.glob("*.md"), key=lambda p: (order.get(p.stem, 99), p.stem)):
            if md_path == main_path:
                continue
            m, b = parse_front_matter(md_path.read_text(encoding="utf-8"))
            d = Doc(md_path, f"profiles/{pid}/{md_path.stem}/", pid, m, b)
            d.profile = prof
            docs.append(d)
        prof.docs = docs
        profiles.append(prof)
    project_docs = []
    for md_path in sorted((ROOT / "docs").glob("*.md")):
        m, b = parse_front_matter(md_path.read_text(encoding="utf-8"))
        project_docs.append(Doc(md_path, f"docs/{md_path.stem}/", "docs", m, b, kind="doc"))
    return profiles, project_docs


def doc_label(doc: Doc) -> str:
    for stem, label in COMPANION_ORDER:
        if doc.source.stem == stem:
            return label
    return doc.title or doc.source.stem.replace("-", " ").capitalize()


# --------------------------------------------------------------------------
# Page bodies


def meta_panel(doc: Doc, site: Site, md_index: dict[str, Doc]) -> str:
    rows = []
    for key, value in doc.meta.items():
        label = humanize(key)
        if key in DATE_KEYS:
            shown = f'<time datetime="{esc(value)}">{esc(human_date(value))}</time>'
        elif key in FILE_KEYS:
            target = posixpath.normpath(posixpath.join(posixpath.dirname(doc.repo_path), value))
            if target in md_index:
                t = md_index[target]
                shown = f'<a href="{esc(rel_url(doc.url, t.url))}">{esc(doc_label(t))}</a>'
            else:
                shown = esc(value)
        elif key.endswith("_status"):
            shown = f'<span class="pill pill-warn">{esc(status_label(value))}</span>'
        elif key in ("profile_id", "companion_version", "profile_version"):
            shown = f"<code>{esc(value)}</code>"
        else:
            shown = esc(value)
        rows.append(f"<div><dt>{esc(label)}</dt><dd>{shown}</dd></div>")
    change = git_last_change(doc.source)
    prov = [
        f'<div><dt>Canonical source</dt><dd><a href="{REPO_URL}/blob/{REPO_BRANCH}/{doc.repo_path}"><code>{esc(doc.repo_path)}</code></a></dd></div>',
        f'<div><dt>Markdown on this site</dt><dd><a href="{esc(rel_url(doc.url, doc.raw_url))}">{esc(doc.source.name)}</a></dd></div>',
    ]
    if change:
        prov.append(
            f'<div><dt>Last changed</dt><dd><time datetime="{change["date"]}">{esc(human_date(change["date"]))}</time> in commit '
            f'<a href="{REPO_URL}/commit/{change["sha"]}"><code>{change["short"]}</code></a></dd></div>')
    prov.append(f'<div><dt>Change history</dt><dd><a href="{REPO_URL}/commits/{REPO_BRANCH}/{doc.repo_path}">All changes to this file</a></dd></div>')
    record_title = "Profile record" if doc.kind == "profile" else "Document record"
    meta_html = f'<dl class="record">{"".join(rows)}</dl>' if rows else ""
    return (f'<section class="record-panel" aria-labelledby="record-h"><h2 id="record-h">{record_title}</h2>'
            f'{meta_html}<h3 class="record-sub">Provenance</h3><dl class="record">{"".join(prov)}</dl></section>')


def side_nav(doc: Doc) -> str:
    toc = "".join(f'<li><a href="#{esc(i)}">{n}</a></li>' for i, n in doc.toc)
    toc_html = f'<div class="side-toc-block"><h2 class="side-h">On this page</h2><ol class="side-toc">{toc}</ol></div>' if toc else ""
    docs_html = ""
    if doc.profile:
        items = []
        for d in doc.profile.docs:
            cur = ' aria-current="page"' if d is doc else ""
            items.append(f'<li><a href="{esc(rel_url(doc.url, d.url))}"{cur}>{esc(doc_label(d))}</a></li>')
        docs_html = f'<h2 class="side-h">Profile documents</h2><ul class="side-docs">{"".join(items)}</ul>'
    return f'<nav class="side" aria-label="Document navigation">{docs_html}{toc_html}</nav>'


def mobile_toc(doc: Doc) -> str:
    if not doc.toc:
        return ""
    toc = "".join(f'<li><a href="#{esc(i)}">{n}</a></li>' for i, n in doc.toc)
    return f'<details class="mobile-toc"><summary>On this page</summary><ol>{toc}</ol></details>'


def doc_page(doc: Doc, site: Site, md_index: dict[str, Doc]) -> None:
    crumbs: list[tuple[str, str]] = [("", "Home")]
    if doc.profile:
        crumbs.append(("profiles/", "Profiles"))
        if doc.kind != "profile":
            crumbs.append((doc.profile.url, doc.profile.meta.get("title", doc.profile.pid)))
    else:
        crumbs.append(("about/", "About"))
    eyebrow = {"profile": "Governed Program Profile · unofficial prototype",
               "companion": f"Profile document · {doc.profile.pid if doc.profile else ''}",
               "doc": "Project document"}[doc.kind]
    version = doc.meta.get("profile_version") or doc.meta.get("companion_version")
    version_html = f'<p class="doc-version">Version <strong>{esc(version)}</strong></p>' if version else ""
    body = f"""
<div class="doc-layout">
  {side_nav(doc)}
  <article class="doc" id="content-article">
    <header class="doc-head">
      <p class="eyebrow">{esc(eyebrow)}</p>
      <h1>{doc.title}</h1>
      {version_html}
    </header>
    {meta_panel(doc, site, md_index)}
    {mobile_toc(doc)}
    <div class="prose">
{doc.html}
    </div>
  </article>
</div>"""
    desc = f"{re.sub(r'<[^>]+>', '', doc.title)}. Unofficial independent research by Jordan Forge."
    site.page(doc.url, html.unescape(re.sub(r"<[^>]+>", "", doc.title)), body, desc,
              "profiles" if doc.profile else "about", crumbs, wide=True)


def count_ids(prof: Profile, pattern: str) -> int:
    rx = re.compile(pattern)
    return sum(1 for d in prof.docs for i in d.ids if rx.match(i))


def profile_stats(prof: Profile) -> list[tuple[int, str]]:
    return [
        (count_ids(prof, r"^[A-Z]+-F\d\d$"), "public functions"),
        (count_ids(prof, r"^[A-Z]+-I\d\d$"), "inputs and evidence"),
        (count_ids(prof, r"^REL-\d\d$"), "related authorities"),
        (count_ids(prof, r"^S\d\d$"), "cited public sources"),
        (count_ids(prof, r"^Q\d\d$"), "open questions"),
    ]


def profile_card(prof: Profile, from_url: str) -> str:
    m = prof.meta
    stats = "".join(f"<li><strong>{n}</strong> {esc(label)}</li>" for n, label in profile_stats(prof) if n)
    return f"""
<article class="card profile-card">
  <p class="eyebrow"><span class="pill pill-warn">{esc(status_label(m.get('profile_status', 'unofficial-prototype')))}</span> <span class="muted">Version {esc(m.get('profile_version', ''))} · {esc(m.get('jurisdiction', ''))}</span></p>
  <h3><a href="{esc(rel_url(from_url, prof.url))}">{esc(m.get('title', prof.pid))}</a></h3>
  <dl class="mini">
    <div><dt>Accountable authority</dt><dd>{esc(m.get('accountable_authority', ''))}</dd></div>
    <div><dt>Profile identifier</dt><dd><code>{esc(prof.pid)}</code></dd></div>
    <div><dt>Sources checked</dt><dd>{esc(human_date(m.get('sources_checked', '')))}</dd></div>
  </dl>
  <ul class="stats">{stats}</ul>
</article>"""


def catalogue_page(profiles: list[Profile], site: Site) -> None:
    url = "profiles/"
    rows = []
    for p in profiles:
        m = p.meta
        rows.append(
            f'<tr><td><a href="{esc(rel_url(url, p.url))}">{esc(m.get("title", p.pid))}</a><br><code class="small">{esc(p.pid)}</code></td>'
            f'<td>{esc(m.get("jurisdiction", ""))}</td><td>{esc(m.get("accountable_authority", ""))}</td>'
            f'<td><code>{esc(m.get("profile_version", ""))}</code></td>'
            f'<td><span class="pill pill-warn">{esc(status_label(m.get("profile_status", "")))}</span></td>'
            f'<td>{esc(human_date(m.get("sources_checked", "")))}</td><td>{esc(human_date(m.get("next_review_due", "")))}</td></tr>')
    cards = "".join(profile_card(p, url) for p in profiles)
    body = load_template("catalogue.html").substitute(
        count=len(profiles), plural="" if len(profiles) == 1 else "s", cards=cards, rows="".join(rows),
        catalogue_json=rel_url(url, "profiles/index.json"))
    site.page(url, "Profile catalogue", body,
              "Catalogue of unofficial Governed Program Profiles published as independent Jordan Forge research.",
              "profiles", [("", "Home")])


def extract_scenario(journey: "Journey") -> str:
    """The fictional scenario belongs to the journey that composes the profiles.

    Falls back to a selected profile's evaluation questions for journeys that
    do not state their own scenario.
    """
    bodies = [journey.body] + [d.body_md for p in journey.profiles for d in p.docs if d.source.stem == "evaluation-questions"]
    for body in bodies:
        m = re.search(r"## (?:Demonstration s|S)cenario[^\n]*\n+((?:>.*\n?)+)", body)
        if m:
            return " ".join(line.lstrip("> ").strip() for line in m.group(1).splitlines()).strip()
    raise SystemExit("Could not find the demonstration scenario in the journey or evaluation-questions.md")


def document_blocks(profiles: list[Profile], site: Site, stems: tuple[str, ...] | None = None) -> str:
    """Canonical Markdown, verbatim, between BEGIN and END markers.

    Shared by the self-contained prompt and the plain-text bundles, so an
    assistant gets the same text whether it is pasted in or fetched."""
    included = []
    for p in profiles:
        for d in p.docs:
            if stems is None or d.source.stem in stems:
                raw = d.source.read_text(encoding="utf-8").strip()
                included.append(f"===== BEGIN {d.repo_path} (published at {site.abs_url(d.url)}) =====\n{raw}\n===== END {d.repo_path} =====")
    return "\n\n".join(included)


BUNDLE_URL = "demo/profiles.txt"  # one plain-text file holding everything the short prompt needs


def build_prompts(profiles: list[Profile], site: Site, scenario: str) -> tuple[str, str]:
    links = []
    for p in profiles:
        links.append(f"- {p.meta.get('title', p.pid)} (version {p.meta.get('profile_version', '')}): {site.abs_url(p.url)}")
        for d in p.docs:
            if d.source.stem == "sources":
                links.append(f"- Its sources: {site.abs_url(d.url)}")
    short = Template((SITE_DIR / "prompts" / "demo-prompt.txt").read_text(encoding="utf-8")).substitute(
        profile_links="\n".join(links), bundle_url=site.abs_url(BUNDLE_URL), scenario=scenario,
        demo_url=site.abs_url("demo/")).strip() + "\n"
    full = Template((SITE_DIR / "prompts" / "fallback-prompt.txt").read_text(encoding="utf-8")).substitute(
        scenario=scenario, documents=document_blocks(profiles, site, ("profile", "sources")),
        demo_url=site.abs_url("demo/")).strip() + "\n"
    return short, full


def extract_events(journey: "Journey") -> str:
    """Suggested situations: the journey's "Things to try" list, or else the
    opening line and events of a selected profile's evaluation protocol."""
    items = []
    m = re.search(r"## Things to try\n+((?:- .*\n?)+)", journey.body)
    if m:
        for line in m.group(1).splitlines():
            lm = re.match(r'- \*\*(.+?):\*\*\s*(.+)', line)
            if lm:
                items.append((lm.group(1).strip(), lm.group(2).strip().strip('"')))
    for p in ([] if items else journey.profiles):
        for d in p.docs:
            if d.source.stem != "evaluation-protocol":
                continue
            m = re.search(r"### 4\.2 Opening.*?\n>\s*(.+?)\n", d.body_md, re.S)
            if m:
                items.append(("Start", m.group(1).strip().strip('"')))
            for em in re.finditer(r"^\| E\d+\. ([^|]+?) \| (.+?) \|", d.body_md, re.M):
                items.append((em.group(1).strip(), em.group(2).strip().strip('"')))
            break
        if items:
            break
    return "\n".join(f'    <li><strong>{esc(label)}:</strong> "{esc(text)}"</li>' for label, text in items)


def demo_page(journey: "Journey", site: Site, short: str, full: str) -> None:
    url = "demo/"
    profiles = journey.profiles
    (site.out / "demo").mkdir(parents=True, exist_ok=True)
    (site.out / "demo" / "demo-prompt.txt").write_text(short, encoding="utf-8")
    (site.out / "demo" / "fallback-prompt.txt").write_text(full, encoding="utf-8")
    words = len(full.split())
    body = load_template("demo.html").substitute(
        try_items=extract_events(journey),
        profile_links=profile_links(url, profiles), short_prompt=esc(short), full_prompt=esc(full),
        full_chars=f"{len(full):,}", full_words=f"{words:,}", short_words=f"{len(short.split()):,}",
        evaluation_url=rel_url(url, "docs/mine-to-market-evaluation/"),
        protocol_url=next((rel_url(url, d.url) for p in profiles for d in p.docs if d.source.stem == "evaluation-protocol"), rel_url(url, "profiles/")),
    )
    site.page(url, "Try the demonstration", body,
              "Copy a self-contained prompt into ChatGPT or Microsoft Copilot and explore a fictional mineral exploration journey grounded in independently published program profiles.",
              "demo", [("", "Home")])


def profile_links(from_url: str, profiles: list[Profile]) -> str:
    """Links to each profile a demonstration bundles, in the journey's order."""
    return "".join(f'<li><a href="{esc(rel_url(from_url, p.url))}">{esc(p.meta.get('title', p.pid))}</a></li>' for p in profiles)


@dataclass
class Journey:
    source: Path
    meta: dict[str, str]
    body: str
    profiles: list[Profile]

    @property
    def url(self) -> str:
        return f"journeys/{self.meta['journey_id']}/"

    @property
    def has_demo(self) -> bool:
        return self.meta.get("demo") == "mining"

    @property
    def label(self) -> str:
        return "Prototype: exploration to drilling" if self.has_demo else "Future illustration · no demonstration yet"


def discover_journeys(profiles: list[Profile]) -> list[Journey]:
    """Journey records refer to independent profiles by ID, not by ownership."""
    by_id = {p.pid: p for p in profiles}
    journeys = []
    for path in sorted((ROOT / "journeys").glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        if meta.get("journey_id") != path.stem or not re.fullmatch(r"[a-z0-9-]+", path.stem):
            raise SystemExit(f"Invalid journey identifier: {path}")
        for key in ("title", "outcome", "goal", "status", "order"):
            if not meta.get(key):
                raise SystemExit(f"Missing {key}: {path}")
        if meta["status"] not in ("prototype", "proposed"):
            raise SystemExit(f"Invalid journey status: {path}")
        ids = [pid.strip() for pid in meta.get("profile_ids", "").split(",") if pid.strip()]
        if any(pid not in by_id for pid in ids) or len(ids) != len(set(ids)):
            raise SystemExit(f"Unknown or duplicate profile reference: {path}")
        if meta.get("demo") not in (None, "", "mining"):
            raise SystemExit(f"Unsupported demonstration: {path}")
        if meta.get("demo") and (meta["status"] != "prototype" or not ids):
            raise SystemExit(f"Demonstration requires a prototype and profiles: {path}")
        journeys.append(Journey(path, meta, body, [by_id[pid] for pid in ids]))
    return sorted(journeys, key=lambda j: (int(j.meta["order"]), j.meta["journey_id"]))


def journey_card(j: Journey, from_url: str) -> str:
    m = j.meta
    return f"""
<article class="card journey-card">
  <p class="eyebrow">{esc(m['outcome'])}</p>
  <h3><a href="{esc(rel_url(from_url, j.url))}">{esc(m['title'])}</a></h3>
  <p class="journey-goal">“{esc(m['goal'])}”</p>
  <p class="journey-status">{esc(j.label)}</p>
</article>"""


def journey_pages(journeys: list[Journey], site: Site) -> None:
    url = "journeys/"
    cards = "".join(journey_card(j, url) for j in journeys)
    body = f"""
<header class="page-head">
  <h1>Journeys</h1>
  <p class="lead">Different objectives and circumstances, one reusable pattern. Choose a journey to see how independent organizations and assistance could help people and businesses get the job done.</p>
</header>
<h2 class="visually-hidden">Illustrative journeys</h2>
<div class="grid-3">{cards}</div>
<p class="section-tight"><a href="../profiles/">Browse program profiles independently of any journey</a></p>"""
    site.page(url, "Journeys", body, "Illustrative economic growth, housing supply and independent living journeys.", "journeys", [("", "Home")])
    for j in journeys:
        m = j.meta
        cards = "".join(profile_card(p, j.url) for p in j.profiles)
        demo = (f'<p><a class="button button-primary" href="{esc(rel_url(j.url, "demo/"))}">Experience the AI-guided mining journey</a></p>'
                if j.has_demo else "")
        profile_block = (f'<section class="section-tight"><h2>Profiles used in this prototype</h2><div class="card-grid">{cards}</div></section>'
                         if cards else '<p class="small muted">No program profiles have been selected for this illustration.</p>')
        body = f"""
<header class="page-head">
  <p class="eyebrow">{esc(m['outcome'])}</p>
  <h1>{esc(m['title'])}</h1>
  <p class="lead">“{esc(m['goal'])}”</p>
  <p class="small muted">{esc(j.label)}</p>
  {demo}
</header>
<div class="prose">{markdown.markdown(j.body)}</div>
{profile_block}
<p><a href="{esc(rel_url(j.url, "profiles/"))}">Browse all program profiles</a></p>"""
        site.page(j.url, m["title"], body, m["goal"], "journeys", [("", "Home"), ("journeys/", "Journeys")])
        # Publish the source record alongside the HTML; it is not a program profile.
        raw = f"journeys/{m['journey_id']}.md"
        site.write(raw, j.source.read_text(encoding="utf-8"))


def home_page(profiles: list[Profile], site: Site, journeys: list[Journey], demo: Journey) -> None:
    lead = demo.profiles[0]
    body = load_template("home.html").substitute(
        profile_url=rel_url("", lead.url),
        journey_cards="".join(journey_card(j, "") for j in journeys),
        cards="".join(profile_card(p, "") for p in profiles),
    )
    site.page("", "The Economics of Coordination · Governed Program Profiles", body,
              "Independent Jordan Forge research: start with mining, build reusable trusted digital infrastructure for the whole economy.",
              "home")


def about_page(project_docs: list[Doc], site: Site) -> None:
    url = "about/"
    items = "".join(f'<li><a href="{esc(rel_url(url, d.url))}">{d.title}</a></li>' for d in project_docs)
    body = load_template("about.html").substitute(docs=items)
    site.page(url, "About this research", body,
              "About the Governed Program Profiles research project, what is real, what is proposed and what is simulated.",
              "about", [("", "Home")])


def not_found_page(site: Site) -> None:
    body = load_template("404.html").substitute(root=site.site_url)
    # 404.html is served from any path, so links must be absolute.
    layout = site.layout.substitute(
        title="Page not found · Governed Program Profiles", description="Page not found.",
        canonical=site.site_url + "404.html", root=site.site_url,
        nav=f'<li><a href="{site.site_url}">Home</a></li><li><a href="{site.site_url}journeys/">Journeys</a></li>'
            f'<li><a href="{site.site_url}profiles/">Program Profiles</a></li>'
            f'<li><a href="{site.site_url}demo/">Try the demonstration</a></li><li><a href="{site.site_url}about/">About</a></li>',
        breadcrumbs="", body=body, wide="", build_date=human_date(site.build_date), repo=REPO_URL)
    (site.out / "404.html").write_text(layout, encoding="utf-8")


BUNDLE_NOTICE = (
    "Independent research and demonstration by Jordan Forge. Not an official Government of British Columbia "
    "publication. These Governed Program Profiles are unofficial prototypes: they are not legal advice and no "
    "authority has reviewed or endorsed them. Any scenario is fictional and no application is made.")


def text_bundles(profiles: list[Profile], demo_profiles: list[Profile], site: Site) -> None:
    """Plain-text bundles of the canonical Markdown, for assistants that fetch a URL.

    One request returns complete text with no navigation, scripts or markup to
    strip, which is where web retrieval by assistants most often goes wrong."""
    def write(rel: str, title: str, scope: str, profs: list[Profile], stems: tuple[str, ...] | None) -> None:
        listing = "\n".join(f"- {d.repo_path}" for p in profs for d in p.docs if stems is None or d.source.stem in stems)
        text = (f"# {title}\n\n{BUNDLE_NOTICE}\n\n{scope}\n\nGenerated {site.build_date} from {REPO_URL}. "
                f"Each document appears in full, unchanged, between BEGIN and END markers:\n{listing}\n\n"
                f"{document_blocks(profs, site, stems)}\n\n===== END OF FILE =====\n")
        (site.out / rel).parent.mkdir(parents=True, exist_ok=True)
        (site.out / rel).write_text(text, encoding="utf-8")

    write(BUNDLE_URL, "Governed Program Profiles: demonstration bundle",
          "The profiles and source registers used by the demonstration prompt at " + site.abs_url("demo/") + ".",
          demo_profiles, ("profile", "sources"))
    write("llms-full.txt", "Governed Program Profiles: full text",
          "Every published profile with all of its companion documents.", profiles, None)


def machine_files(profiles: list[Profile], project_docs: list[Doc], site: Site, short: str) -> None:
    catalogue = {
        "publisher": "Jordan Forge (independent research; not an official government publication)",
        "generated": site.build_date,
        "profiles": [{
            **p.meta,
            "html_url": site.abs_url(p.url),
            "markdown_url": site.abs_url(p.main.raw_url),
            "documents": [{"title": html.unescape(re.sub(r"<[^>]+>", "", d.title)), "html_url": site.abs_url(d.url),
                           "markdown_url": site.abs_url(d.raw_url)} for d in p.docs],
        } for p in profiles],
    }
    (site.out / "profiles").mkdir(parents=True, exist_ok=True)
    (site.out / "profiles" / "index.json").write_text(json.dumps(catalogue, indent=2) + "\n", encoding="utf-8")

    lines = ["# Governed Program Profiles", "",
             "> Independent research and demonstration by Jordan Forge. Not an official Government of British Columbia publication. "
             "Profiles are unofficial prototypes: they are not legal advice and no authority has reviewed or endorsed them. "
             "Scenarios are fictional and no application is made.", ""]
    for p in profiles:
        lines.append(f"## {p.meta.get('title', p.pid)}")
        lines.append("")
        for d in p.docs:
            lines.append(f"- [{html.unescape(re.sub(r'<[^>]+>', '', d.title))}]({site.abs_url(d.url)}): Markdown at {site.abs_url(d.raw_url)}")
        lines.append("")
    lines += ["## Plain text", "",
              f"- [Full text of every profile and companion document]({site.abs_url('llms-full.txt')})",
              f"- [Demonstration bundle: the profiles and sources the demonstration uses]({site.abs_url(BUNDLE_URL)})", ""]
    lines += ["## Project", ""]
    lines += [f"- [{html.unescape(re.sub(r'<[^>]+>', '', d.title))}]({site.abs_url(d.url)})" for d in project_docs]
    lines += [f"- [Journey catalogue]({site.abs_url('journeys/')})"]
    lines += [f"- [Demonstration and prompts]({site.abs_url('demo/')})", f"- [Machine-readable catalogue]({site.abs_url('profiles/index.json')})", ""]
    (site.out / "llms.txt").write_text("\n".join(lines), encoding="utf-8")

    urls = "".join(f"  <url><loc>{esc(site.abs_url(u))}</loc></url>\n" for u in site.pages)
    (site.out / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")
    (site.out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site.abs_url('sitemap.xml')}\n", encoding="utf-8")
    (site.out / ".nojekyll").write_text("", encoding="utf-8")
    # IndexNow ownership proof: the key is served at /<key>.txt (see indexnow.py).
    key = (SITE_DIR / "indexnow-key.txt").read_text(encoding="utf-8").strip()
    (site.out / f"{key}.txt").write_text(key + "\n", encoding="utf-8")


# --------------------------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--site-url", default=os.environ.get("SITE_URL", DEFAULT_SITE_URL))
    args = ap.parse_args()

    out = Path(args.out).resolve()
    if out == ROOT or ROOT.is_relative_to(out):
        raise SystemExit("Refusing to write over the repository")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    site = Site(out, args.site_url)

    profiles, project_docs = discover()
    all_docs = [d for p in profiles for d in p.docs] + project_docs
    md_index = {d.repo_path: d for d in all_docs}

    # Pass 1: render, anchor identifiers, collect them into per-scope registries.
    registry: dict[str, dict[str, str]] = {}
    for d in all_docs:
        body, d.toc, d.title = render_markdown(d.body_md)
        body, d.ids = add_anchors(body)
        for ident in d.ids:
            registry.setdefault(d.scope, {}).setdefault(ident, f"{d.url}#{ident}")
        d.html = body

    # Pass 2: cross-link and write.
    for d in all_docs:
        body = rewrite_links(d, d.html, md_index)
        body = linkify(body, d, registry)
        d.html = wrap_tables(body)
        doc_page(d, site, md_index)
        raw_dest = out / d.raw_url
        raw_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(d.source, raw_dest)

    journeys = discover_journeys(profiles)
    demos = [j for j in journeys if j.has_demo]
    if len(demos) != 1:
        raise SystemExit("Expected exactly one active mining demonstration")
    demo = demos[0]
    # A journey explicitly selects its profiles. New unrelated profiles do not
    # silently enter the mining scenario or inflate its self-contained prompt.
    scenario = extract_scenario(demo)
    short, full = build_prompts(demo.profiles, site, scenario)
    home_page(profiles, site, journeys, demo)
    journey_pages(journeys, site)
    catalogue_page(profiles, site)
    demo_page(demo, site, short, full)
    about_page(project_docs, site)
    not_found_page(site)
    shutil.copytree(SITE_DIR / "assets", out / "assets")
    text_bundles(profiles, demo.profiles, site)
    machine_files(profiles, project_docs, site, short)

    print(f"Built {len(site.pages)} pages from {len(all_docs)} Markdown files into {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

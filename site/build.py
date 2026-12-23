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
    overview: str = ""
    offer: str = ""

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


def add_anchors(body: str, toc: list[tuple[str, str]]) -> tuple[str, list[str]]:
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
        # Keep the table of contents aligned when a heading gets a stable ID.
        for index, (slug, name) in enumerate(toc):
            if slug == m.group(2):
                toc[index] = (ident, name)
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
    return "".join(out).replace("<th>", '<th scope="col">')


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
                     ("profiles/", "Profiles", "profiles"),
                     ("demo/", "Try it", "demo"), ("about/", "About", "about")]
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
        pid = meta.get("profile_id")
        if pid != folder.name or not re.fullmatch(r"[a-z0-9-]+", pid):
            raise SystemExit(f"Invalid profile identifier: {main_path}")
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
    toc_html = f'<div class="side-toc-block"><p class="side-h">On this page</p><ol class="side-toc">{toc}</ol></div>' if toc else ""
    docs_html = ""
    if doc.profile:
        items = []
        for d in doc.profile.docs:
            cur = ' aria-current="page"' if d is doc else ""
            items.append(f'<li><a href="{esc(rel_url(doc.url, d.url))}"{cur}>{esc(doc_label(d))}</a></li>')
        docs_html = f'<p class="side-h">Profile documents</p><ul class="side-docs">{"".join(items)}</ul>'
    return f'<nav class="side" aria-label="Document navigation">{docs_html}{toc_html}</nav>'


def mobile_toc(doc: Doc) -> str:
    if not doc.toc:
        return ""
    toc = "".join(f'<li><a href="#{esc(i)}">{n}</a></li>' for i, n in doc.toc)
    return f'<details class="mobile-toc"><summary>On this page</summary><ol>{toc}</ol></details>'


def doc_page(doc: Doc, site: Site, md_index: dict[str, Doc], exercises: list[Exercise]) -> None:
    crumbs: list[tuple[str, str]] = [("", "Home")]
    if doc.profile:
        crumbs.append(("profiles/", "Profiles"))
        if doc.kind != "profile":
            crumbs.append((doc.profile.url, doc.profile.meta.get("title", doc.profile.pid)))
    else:
        crumbs.append(("about/", "About"))
    eyebrow = {"profile": "Governed Program Profile · prototype",
               "companion": f"Profile document · {doc.profile.pid if doc.profile else ''}",
               "doc": "Project document"}[doc.kind]
    version = doc.meta.get("profile_version") or doc.meta.get("companion_version")
    version_html = f'<p class="doc-version">Version <strong>{esc(version)}</strong></p>' if version else ""
    text = f'<div class="prose">{doc.html}</div>'
    raw = esc(rel_url(doc.url, doc.raw_url))
    markdown_link = f'<p class="small"><a href="{raw}">Read canonical Markdown</a></p>'
    record = meta_panel(doc, site, md_index)
    guided = doc.kind == "profile" and bool(doc.profile and doc.profile.overview)
    if guided and doc.profile:
        # A guide stays independent of the journeys that happen to use the profile.
        examples = "".join(
            f'<a class="arrow-link" href="{rel_url(doc.url, e.url)}">{esc(e.meta["exercise"])}</a>'
            for e in exercises if doc.profile in e.profiles)
        related = "".join(f'<li><a href="{rel_url(doc.url, d.url)}">{esc(doc_label(d))}</a></li>'
                          for d in doc.profile.docs if d is not doc)
        body = load_template("profile.html").substitute(
            name=doc.title, jurisdiction=esc(doc.meta.get("jurisdiction", "")), guide=doc.profile.overview,
            examples=examples, record=markdown_link + record, related=related,
            menu=side_nav(doc), contents=mobile_toc(doc), text=text,
            root=rel_url(doc.url, ""))
    else:
        body = f"""
<div class="doc-layout">
  {side_nav(doc)}
  <article class="doc" id="content-article">
    <header class="doc-head">
      <p class="eyebrow">{esc(eyebrow)}</p>
      <h1>{doc.title}</h1>
      {version_html}
    </header>
    {markdown_link}
    <details><summary>Publication record and sources</summary>{record}</details>
    {mobile_toc(doc)}
    {text}
  </article>
</div>"""
    desc = f"{re.sub(r'<[^>]+>', '', doc.title)}. Research by Jordan Forge using public material."
    site.page(doc.url, html.unescape(re.sub(r"<[^>]+>", "", doc.title)), body, desc,
              "profiles" if doc.profile else "about", crumbs, wide=not guided)


def prepare_overview(prof: Profile) -> None:
    """Optional plain-language guide, reviewed against one version and its row IDs."""
    path = SITE_DIR / "overviews" / f"{prof.pid}.md"
    if not path.exists():
        return
    meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
    if meta.get("profile_version") != prof.meta["profile_version"]:
        raise SystemExit(f"Review outdated overview: {path}")
    rows = []
    citations = []
    for line in body.strip().splitlines():
        match = re.fullmatch(r"- \*\*(.+?)\*\* (.+?) ((?:" + ID_RE + r" *)+)", line)
        if not match:
            raise SystemExit(f"Expected a question, answer and references: {path}: {line}")
        label, answer, refs = match.groups()
        if not rows:
            prof.offer = answer
        links = []
        for ident in refs.split():
            if ident not in prof.main.ids:
                raise SystemExit(f"Review missing reference {ident}: {path}")
            links.append(f'<a class="idref" href="#{ident}">{ident}</a>')
        rows.append(f'<div><dt>{esc(label)}</dt><dd>{esc(answer)}</dd></div>')
        citations.append(f'<li>{esc(label)} <span class="refs">{" ".join(links)}</span></li>')
    prof.overview = (f'<dl class="overview">{"".join(rows)}</dl>'
                     '<details><summary>Check the evidence behind each answer</summary>'
                     f'<ul class="citations">{"".join(citations)}</ul></details>')


def profile_card(prof: Profile, from_url: str) -> str:
    m = prof.meta
    offer = f"<p>{esc(prof.offer)}</p>" if prof.offer else ""
    return f"""
<article class="card profile-card">
  <p class="eyebrow">{esc(m["jurisdiction"])} · Research prototype</p>
  <h3><a href="{esc(rel_url(from_url, prof.url))}">{esc(m["title"])}</a></h3>
  {offer}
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
              "Catalogue of prototype Governed Program Profiles, a Jordan Forge research project.",
              "profiles", [("", "Home")])


@dataclass
class Exercise:
    url: str
    meta: dict[str, str]
    body: str
    profiles: list[Profile]


def extract_scenario(exercise: Exercise) -> str:
    match = re.search(r"^## Demonstration scenario[^\n]*\n+((?:>.*\n?)+)", exercise.body, re.M)
    if not match:
        raise SystemExit(f"Missing scenario: {exercise.url}")
    return " ".join(line.lstrip("> ").strip() for line in match.group(1).splitlines())


def build_prompts(exercise: Exercise, site: Site, change: str = "") -> tuple[str, str]:
    profiles = exercise.profiles
    instructions = Template((SITE_DIR / "prompts/instructions.txt").read_text(encoding="utf-8")).substitute(
        scenario=extract_scenario(exercise), objective=exercise.meta["objective"]).strip()
    if change:
        # Only the CEO's words cross this boundary. Never embed an authored handoff.
        instructions += ("\n\nLatest update from me (supersedes earlier facts or goals where they differ): "
                         + change + ". Start from this update.")
    links = []
    for p in profiles:
        links.append(f"- {p.meta.get('title', p.pid)} (version {p.meta.get('profile_version', '')}): {site.abs_url(p.url)}")
        for d in p.docs:
            if d.source.stem == "sources":
                links.append(f"- Its sources: {site.abs_url(d.url)}")
    short = Template((SITE_DIR / "prompts" / "demo-prompt.txt").read_text(encoding="utf-8")).substitute(
        profile_links="\n".join(links), instructions=instructions).strip() + "\n"
    included = []
    for p in profiles:
        for d in p.docs:
            if d.source.stem in ("profile", "sources"):
                raw = d.source.read_text(encoding="utf-8").strip()
                included.append(f"===== BEGIN {d.repo_path} (published at {site.abs_url(d.url)}) =====\n{raw}\n===== END {d.repo_path} =====")
    full = Template((SITE_DIR / "prompts" / "fallback-prompt.txt").read_text(encoding="utf-8")).substitute(
        instructions=instructions, count=len(included), documents="\n\n".join(included), demo_url=site.abs_url(exercise.url)).strip() + "\n"
    return short, full


def situation_groups(exercise: Exercise, heading: str) -> list[tuple[str, list[tuple[str, str]]]]:
    """Read a complete section. Never silently truncate choices after a blank line."""
    section = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", exercise.body, re.M | re.S)
    groups = []
    for line in section[1].splitlines() if section else []:
        if not line.strip():
            continue
        if line.startswith("### ") and line[4:].strip():
            groups.append((line[4:].strip(), []))
            continue
        item = re.fullmatch(r"- \*\*(.+?):\*\* (.+)", line)
        if not item:
            raise SystemExit(f"Malformed {heading} in {exercise.url}: {line}")
        if not groups:
            groups.append(("", []))
        groups[-1][1].append((item[1], item[2]))
    if not groups or any(not items for _, items in groups):
        raise SystemExit(f"Missing {heading} items in {exercise.url}")
    return groups


def situations(exercise: Exercise, heading: str) -> list[tuple[str, str]]:
    return [item for _, items in situation_groups(exercise, heading) for item in items]


def change_url(exercise: Exercise, label: str) -> str:
    if not label:
        return exercise.url
    slug = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
    if not slug:
        raise SystemExit(f"Missing change slug for {label}")
    return f"{exercise.url}with/{slug}/"


def compare_changes(exercise: Exercise, selected: str = "") -> tuple[str, str]:
    """Return the choice list and one local handoff, independent of the prompts."""
    references = {i: d.url + "#" + i for p in exercise.profiles for d in p.docs for i in d.ids}
    here = change_url(exercise, selected)
    groups = []
    outcome = ""
    seen = set()
    for number, (heading, items) in enumerate(situation_groups(exercise, "What changes?")):
        choices = []
        expanded = not selected and number == 0
        for label, answer in items:
            url = change_url(exercise, label)
            if url in seen:
                raise SystemExit(f"Duplicate change in {exercise.url}: {label}")
            seen.add(url)
            refs = dict.fromkeys(re.findall(rf"\b{ID_RE}\b", answer))
            for ident in refs:
                if ident not in references:
                    raise SystemExit(f"Unknown reference {ident} in {exercise.url}")
            if selected == label:
                expanded = True
                # Leave the explanation readable and keep every citation one click away.
                prose = re.sub(r" \([^()]*\b" + ID_RE + r"\b[^()]*\)", "", answer)
                outcome = f"<p>{esc(prose)}</p>"
                if refs:
                    links = " ".join(f'<a class="idref" href="{rel_url(here, references[i])}">{i}</a>'
                                     for i in refs)
                    outcome += f'<details class="refs"><summary>Check the profile entries</summary>{links}</details>'
            current = ' aria-current="page"' if selected == label else ""
            choices.append(f'<li><a href="{rel_url(here, url + "#outcome")}"{current}>{esc(label)}</a></li>')
        groups.append(f'<details{" open" if expanded else ""}><summary>{esc(heading or "Changes")}</summary>'
                      f'<ul>{"".join(choices)}</ul></details>')
    if selected and not outcome:
        raise SystemExit(f"Unknown change in {exercise.url}: {selected}")
    return "".join(groups), outcome


PASTE_LIMIT = 12_000  # Editorial target per message. Total context must still fit.


def paste_parts(prompt: str, limit: int = PASTE_LIMIT) -> list[tuple[str, str]]:
    """Pack consecutive lines across records. Keep BEGIN with its first line when possible."""
    if limit < 1:
        raise ValueError('Paste limit must be positive')
    parts = []
    label = "Instructions and scenario"
    while prompt:
        end = min(limit, len(prompt))
        if end < len(prompt):
            end = prompt.rfind("\n", 0, end) + 1 or end
            heading = prompt.rfind("\n## ", 0, end)
            if heading >= 0 and prompt.count("\n", heading, end) <= 2:
                end = heading + 1
            marker = prompt.rfind("\n===== BEGIN ", 0, end)
            if marker >= 0 and prompt.count("\n", marker, end) <= 2:
                end = marker + 1
        chunk, prompt = prompt[:end], prompt[end:]
        starts = re.findall(r"^===== BEGIN (\S+)", chunk, re.M)
        if starts and chunk.startswith("===== BEGIN "):
            label = starts[0]
        parts.append((label, chunk))
        if starts:
            label = starts[-1]
    return parts


# Reuse the illustrative map on the matching drilling exercises only.
MAP_STATES = {
    "demo/with/the-crossing-was-on-our-exploration-application/": "filed",
    "demo/with/we-add-a-crossing-after-filing/": "added",
    "demo/with/we-only-want-to-check-title-today/": "title-only",
}


def field_map(state: str, description: str) -> str:
    return load_template("field-map.svg").substitute(state=state, description=esc(description))


def demo_page(exercise: Exercise, exercises: list[Exercise], site: Site, change: str = "") -> None:
    url, m = change_url(exercise, change), exercise.meta
    choices, outcome = compare_changes(exercise, change)
    short, full = build_prompts(exercise, site, change)
    site.write(url + "demo-prompt.txt", short)
    site.write(url + "fallback-prompt.txt", full)
    # Copy ranges refer to the existing full prompt. No second copy or runtime fetch.
    offset = 0
    downloads = []
    for index, (label, part) in enumerate(paste_parts(full), 1):
        name = f"part-{index}.txt"
        site.write(url + name, part)
        downloads.append(
            f'<li><div class="part"><span><a href="{name}" download>Part {index} · starts with {esc(label)}</a>'
            f'<br>{len(part):,} characters</span>'
            f'<button type="button" class="button button-ghost js-only" data-copy="full-prompt" '
            f'data-part="{index}" data-start="{offset}" data-end="{offset + len(part)}">'
            f'Copy part {index}</button></div></li>')
        offset += len(part)
    switches = "".join(
        f'<a href="{rel_url(url, other.url)}"{" aria-current=\"page\"" if other == exercise else ""}>'
        f'{esc(other.meta["exercise"])}</a>' for other in exercises)
    if url in MAP_STATES:
        scene = field_map(MAP_STATES[url], change)
    elif url == "demo/mine-planning/with/we-have-a-survey-from-exploration/":
        scene = (f'<img class="survey-plan" src="{rel_url(url, "assets/survey.svg")}" '
                 'alt="The exploration survey covers only part of the new design." width="480" height="318">')
    else:
        scene = (f'<img src="{rel_url(url, "assets/exploration.webp")}" alt="Exploration camp beside a mountain creek." '
                 'width="1536" height="1024">')
    body = load_template("demo.html").substitute(
        switches=switches, changes=choices, part_count=len(downloads), parts="".join(downloads),
        outcome=outcome or f'<p>{esc(m["progress"])}</p><p><strong>Next</strong> · {esc(m["next"])}</p>',
        update=esc(change or "Starting brief"),
        reset=f'<a href="{rel_url(url, exercise.url)}#outcome">Start fresh</a>' if change else "",
        context="Your change" if change else "Starting point",
        scene=scene,
        documents=full.count("===== BEGIN "),
        title=esc(m["exercise"]), objective=esc(m["objective"]), scenario=esc(extract_scenario(exercise)),
        try_items="".join(f"<li><strong>{esc(label)}</strong> {esc(text)}</li>"
                          for label, text in situations(exercise, "Things to try")),
        profile_links=profile_links(url, exercise.profiles), short_prompt=esc(short), full_prompt=esc(full),
        full_chars=f"{len(full):,}", full_words=f"{len(full.split()):,}", short_words=f"{len(short.split()):,}",
        evaluation_url=rel_url(url, "docs/mine-to-market-evaluation/"),
    )
    title = m["exercise"] + (f" · {change}" if change else "")
    site.page(url, title, body, m["objective"], "demo", [("", "Home"), ("journeys/", "Journeys")])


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
        return "Prototype · drilling and mine planning" if self.has_demo else "Future illustration · no demonstration yet"


def select_profiles(meta: dict[str, str], profiles: list[Profile], path: Path) -> list[Profile]:
    by_id = {p.pid: p for p in profiles}
    ids = [pid.strip() for pid in meta.get("profile_ids", "").split(",") if pid.strip()]
    if any(pid not in by_id for pid in ids) or len(ids) != len(set(ids)):
        raise SystemExit(f"Unknown or duplicate profile reference: {path}")
    return [by_id[pid] for pid in ids]


def discover_exercises(journey: Journey, profiles: list[Profile]) -> list[Exercise]:
    exercises = [Exercise("demo/", journey.meta, journey.body, journey.profiles)]
    for name in journey.meta.get("cases", "").split(","):
        name = name.strip()
        if not name:
            continue
        url = f"demo/{name}/"
        if not re.fullmatch(r"[a-z0-9-]+", name) or any(e.url == url for e in exercises):
            raise SystemExit(f"Invalid or repeated exercise: {name}")
        path = journey.source.parent / "cases" / f"{name}.md"
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        exercises.append(Exercise(url, meta, body, select_profiles(meta, profiles, path)))
    for exercise in exercises:
        if not exercise.profiles or not all(exercise.meta.get(k) for k in ("exercise", "objective", "progress", "next")):
            raise SystemExit(f"Incomplete exercise: {exercise.url}")
    return exercises


def discover_journeys(profiles: list[Profile]) -> list[Journey]:
    """Journey records refer to independent profiles by ID, not by ownership."""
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
        selected = select_profiles(meta, profiles, path)
        if meta.get("demo") not in (None, "", "mining"):
            raise SystemExit(f"Unsupported demonstration: {path}")
        if meta.get("demo") and (meta["status"] != "prototype" or not selected):
            raise SystemExit(f"Demonstration requires a prototype and profiles: {path}")
        journeys.append(Journey(path, meta, body, selected))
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


def journey_pages(journeys: list[Journey], site: Site, exercises: list[Exercise]) -> None:
    url = "journeys/"
    cards = "".join(journey_card(j, url) for j in journeys)
    body = f"""
<header class="page-head">
  <h1>Journeys</h1>
  <p class="lead">Choose a goal. Try two mining exercises or see what a homeowner or caregiver could reuse.</p>
</header>
<h2 class="visually-hidden">Illustrative journeys</h2>
<div class="grid-3">{cards}</div>
<p class="section-tight"><a href="../profiles/">Browse program profiles independently of any journey</a></p>"""
    site.page(url, "Journeys", body, "Illustrative economic growth, housing supply and independent living journeys.", "journeys", [("", "Home")])
    for j in journeys:
        m = j.meta
        selected = {p.pid: p for p in j.profiles}
        if j.has_demo:
            for exercise in exercises:
                selected.update((p.pid, p) for p in exercise.profiles)
        cards = "".join(profile_card(p, j.url) for p in selected.values())
        demo = "".join(f'<a class="button button-primary" href="{rel_url(j.url, e.url)}">{esc(e.meta["exercise"])}</a> '
                       for e in exercises if j.has_demo)
        overview = j.body.split("## Demonstration scenario")[0] if j.has_demo else j.body
        profile_block = (f'<section class="section-tight"><h2>Profiles in this journey</h2><div class="card-grid">{cards}</div></section>'
                         if cards else '<p class="small muted">No program profiles have been selected for this illustration.</p>')
        body = f"""
<header class="page-head">
  <p class="eyebrow">{esc(m['outcome'])}</p>
  <h1>{esc(m['title'])}</h1>
  <p class="lead">“{esc(m['goal'])}”</p>
  <p class="small muted">{esc(j.label)}</p>
  <div class="prompt-actions">{demo}</div>
</header>
<div class="prose">{markdown.markdown(overview)}</div>
{profile_block}
<p><a href="{esc(rel_url(j.url, "profiles/"))}">Browse all program profiles</a></p>"""
        site.page(j.url, m["title"], body, m["goal"], "journeys", [("", "Home"), ("journeys/", "Journeys")])
        # Publish the source record alongside the HTML; it is not a program profile.
        raw = f"journeys/{m['journey_id']}.md"
        site.write(raw, j.source.read_text(encoding="utf-8"))


def home_page(site: Site, demo: Journey) -> None:
    body = load_template("home.html").substitute(
        field_map=field_map("interactive", "Fictional camp and drill site on opposite sides of a creek. "
                            "The selected plan shows the filed crossing, a new crossing downstream or the claims to check."),
        mine_url=rel_url("", demo.url),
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


def machine_files(profiles: list[Profile], project_docs: list[Doc], site: Site, exercises: list[Exercise]) -> None:
    catalogue = {
        "publisher": "Jordan Forge (research project)",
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
             "> A research project by Jordan Forge using public material. Scenarios are fictional and no application is made.", ""]
    for p in profiles:
        lines.append(f"## {p.meta.get('title', p.pid)}")
        lines.append("")
        for d in p.docs:
            lines.append(f"- [{html.unescape(re.sub(r'<[^>]+>', '', d.title))}]({site.abs_url(d.url)}): Markdown at {site.abs_url(d.raw_url)}")
        lines.append("")
    lines += ["## Project", ""]
    lines += [f"- [{html.unescape(re.sub(r'<[^>]+>', '', d.title))}]({site.abs_url(d.url)})" for d in project_docs]
    lines += [f"- [Journey catalogue]({site.abs_url('journeys/')})"]
    lines += [f"- [Demonstration and prompts]({site.abs_url('demo/')})", f"- [Machine-readable catalogue]({site.abs_url('profiles/index.json')})", ""]
    (site.out / "llms.txt").write_text("\n".join(lines), encoding="utf-8")

    urls = "".join(f"  <url><loc>{esc(site.abs_url(u))}</loc></url>\n" for u in site.pages if "/with/" not in u)
    (site.out / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")
    (site.out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site.abs_url('sitemap.xml')}\n", encoding="utf-8")
    (site.out / ".nojekyll").write_text("", encoding="utf-8")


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
        body, d.ids = add_anchors(body, d.toc)
        scope = registry.setdefault(d.scope, {})
        for ident in d.ids:
            if ident in scope:
                raise SystemExit(f"Duplicate identifier {ident} in {d.scope}")
            scope[ident] = f"{d.url}#{ident}"
        d.html = body

    for prof in profiles:
        prepare_overview(prof)

    journeys = discover_journeys(profiles)
    demos = [j for j in journeys if j.has_demo]
    if len(demos) != 1:
        raise SystemExit("Expected exactly one active mining demonstration")
    demo = demos[0]
    # A journey explicitly selects its profiles. New unrelated profiles do not
    # silently enter the mining scenario or inflate its self-contained prompt.
    exercises = discover_exercises(demo, profiles)

    # Pass 2: cross-link and write.
    for d in all_docs:
        body = rewrite_links(d, d.html, md_index)
        body = linkify(body, d, registry)
        d.html = wrap_tables(body)
        doc_page(d, site, md_index, exercises)
        raw_dest = out / d.raw_url
        raw_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(d.source, raw_dest)

    home_page(site, demo)
    journey_pages(journeys, site, exercises)
    catalogue_page(profiles, site)
    for exercise in exercises:
        demo_page(exercise, exercises, site)
        for label, _ in situations(exercise, "What changes?"):
            demo_page(exercise, exercises, site, label)
    about_page(project_docs, site)
    not_found_page(site)
    shutil.copytree(SITE_DIR / "assets", out / "assets")
    machine_files(profiles, project_docs, site, exercises)

    print(f"Built {len(site.pages)} pages from {len(all_docs)} Markdown files into {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Website generator

The code in this folder is licensed under the Apache License 2.0 ([`LICENSE-CODE`](../LICENSE-CODE)). The content it publishes is licensed CC BY 4.0 ([`LICENSE`](../LICENSE)).

This folder builds the public website for Governed Program Profiles from the canonical Markdown in [`profiles/`](../profiles) and [`docs/`](../docs). The Markdown is the only source of profile content: the generator reads it and never changes it.

Published at <https://jordanforge-ca.github.io/governed-program-profiles/> by the [Website workflow](../.github/workflows/pages.yml) on every push to `main`. Pull requests build the site as a check without publishing it.

## What it produces

| URL | Content |
|---|---|
| `/` | Executive landing page |
| `/profiles/` | Profile catalogue, built from each profile's front matter |
| `/profiles/<profile_id>/` | The profile as HTML, with its profile record and provenance |
| `/profiles/<profile_id>/<document>/` | Each companion document (sources, open questions and so on) |
| `/profiles/<profile_id>/<file>.md` | The canonical Markdown, copied unchanged |
| `/profiles/index.json` | Machine-readable catalogue |
| `/demo/` | Demonstration prompt and self-contained fallback prompt (also as `.txt`) |
| `/docs/<document>/` | Project documents, such as the information model decisions |
| `/llms.txt`, `/sitemap.xml` | Discovery aids for assistants and search engines |

Every page contains its full text as static HTML. JavaScript is used only for the copy buttons.

Identifiers in tables and headings (for example `NOW-F01`, `S22`, `Q19`, `FC-02`, `D14`) get stable fragment links, such as `/profiles/bc-mineral-exploration-permitting/#NOW-F01`, and mentions of them elsewhere link to their definitions.

## Build and preview locally

```sh
pip install -r site/requirements.txt
python site/build.py --out _site --site-url http://localhost:8000/
python -m http.server 8000 --directory _site
```

`--site-url` only affects absolute URLs (canonical links and the URLs written into the prompts). Links between pages are relative.

## Adding a profile

Create `profiles/<profile_id>/profile.md` with front matter like the existing profile's (`profile_id`, `title`, `profile_version`, `profile_status`, `jurisdiction`, `accountable_authority`, `publisher`, `sources_checked`, `next_review_due`). Other `.md` files in the same folder are published as its companion documents. The catalogue, landing page, prompts and `llms.txt` pick it up automatically.

## Where the content comes from

| Site content | Source |
|---|---|
| Profiles and companions | `profiles/*/*.md` |
| Catalogue entries | Front matter of each `profile.md` |
| Scenario on the landing page and in both prompts | The *Scenario* section of `evaluation-questions.md` |
| "Things to try" on the demonstration page | Sections 4.2 and 4.3 of `evaluation-protocol.md` |
| Profile and sources text in the fallback prompt | `profile.md` and `sources.md`, verbatim |
| Prompt instructions | [`prompts/`](prompts) |
| Landing, about and demonstration page copy | [`templates/`](templates) |

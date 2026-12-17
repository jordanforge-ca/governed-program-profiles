# Website generator

The code in this folder is licensed under the Apache License 2.0 ([`LICENSE-CODE`](../LICENSE-CODE)). The content it publishes is licensed CC BY 4.0 ([`LICENSE`](../LICENSE)).

This folder builds the public website for Governed Program Profiles from the canonical Markdown in [`profiles/`](../profiles) [`journeys/`](../journeys) and [`docs/`](../docs). The Markdown is the only source of profile content: the generator reads it and never changes it.

Published at <https://profiles.jordanforge.ca/> by the [Website workflow](../.github/workflows/pages.yml) on every push to `main`. Pull requests build the site as a check without publishing it.

## What it produces

| URL | Content |
|---|---|
| `/` | Executive landing page and mental model |
| `/journeys/` | Journey catalogue, independent of the profile catalogue |
| `/journeys/<journey_id>/` | Journey objective, status and explicit links to reusable profiles |
| `/journeys/<journey_id>.md` | Canonical journey overview |
| `/profiles/` | Profile catalogue, built from each profile's front matter |
| `/profiles/<profile_id>/` | The profile as HTML, with its profile record and provenance |
| `/profiles/<profile_id>/<document>/` | Each companion document (sources, open questions and so on) |
| `/profiles/<profile_id>/<file>.md` | The canonical Markdown, copied unchanged |
| `/profiles/index.json` | Machine-readable catalogue |
| `/demo/` | Self-contained demonstration prompt and experimental short retrieval prompt (also as `.txt`) |
| `/docs/<document>/` | Project documents, such as the information model decisions |
| `/demo/profiles.txt` | Plain-text bundle of the profiles and sources the demonstration uses; the short prompt points here so an assistant needs one fetch |
| `/llms-full.txt` | Plain-text bundle of every profile and companion document |
| `/llms.txt`, `/sitemap.xml`, `/robots.txt` | Discovery aids for assistants and search engines (robots.txt allows all crawlers) |
| `/<key>.txt` | IndexNow key from [`indexnow-key.txt`](indexnow-key.txt); after each deploy, [`indexnow.py`](indexnow.py) asks Bing and other IndexNow engines to recrawl |

Every page contains its full text as static HTML. JavaScript is used only for the copy buttons.

Identifiers in tables and headings (for example `NOW-F01`, `S22`, `Q19`, `FC-02`, `D14`) get stable fragment links, such as `/profiles/bc-mineral-exploration-permitting/#NOW-F01`, and mentions of them elsewhere link to their definitions.

## Build and preview locally

```sh
pip install -r site/requirements.txt
python site/build.py --out _site --site-url http://localhost:8000/
python site/check.py _site
python -m http.server 8000 --directory _site
```

`--site-url` only affects absolute URLs (canonical links and the URLs written into the prompts). Links between pages are relative.

## Adding a profile

Create `profiles/<profile_id>/profile.md` with front matter like the existing profile's (`profile_id`, `title`, `profile_version`, `profile_status`, `jurisdiction`, `accountable_authority`, `publisher`, `sources_checked`, `next_review_due`). Other `.md` files in the same folder are published as its companion documents. The catalogue, landing page and `llms.txt` pick it up automatically. A journey must explicitly reference its identifier to include it in that journey. The existing mining prompt includes only the profile IDs selected by the mining journey.

## Adding a journey

Create a Markdown file under `journeys/` with a stable `journey_id` matching its filename, `title`, `outcome`, `goal`, `status` (prototype or proposed), `order`, and optional comma-separated `profile_ids` from the independent profile catalogue. Write the overview in the Markdown body. The generator creates catalogue cards and a detail page; references are validated and catalogues remain independent.

The existing mining journey uses `demo: mining`. Future illustrations have no demo and must not claim that profiles have been created for them. Adding another working demonstration requires explicit scope approval and a scenario/prompt design, not a new application or copied profile content.

## Where the content comes from

| Site content | Source |
|---|---|
| Profiles and companions | `profiles/*/*.md` |
| Catalogue entries | Front matter of each `profile.md` |
| Journey catalogues and detail pages | `journeys/*.md` |
| Scenario in both mining prompts | The *Scenario* section of `evaluation-questions.md` |
| "Things to try" on the demonstration page | Sections 4.2 and 4.3 of `evaluation-protocol.md` |
| Profile and sources text in the fallback prompt and `/demo/profiles.txt` | `profile.md` and `sources.md`, verbatim |
| Prompt instructions | [`prompts/`](prompts) |
| Landing, about and demonstration page copy | [`templates/`](templates) |

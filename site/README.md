# Website generator

The code in this folder is licensed under the Apache License 2.0 ([`LICENSE-CODE`](../LICENSE-CODE)). The content it publishes is licensed CC BY 4.0 ([`LICENSE`](../LICENSE)).

This folder builds the public website for Governed Program Profiles from the canonical Markdown in [`profiles/`](../profiles) [`journeys/`](../journeys) and [`docs/`](../docs). Canonical profiles are copied unchanged. Optional editorial guides are checked against the canonical version and row identifiers.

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
| `/demo/` | Drilling exercise, full and experimental prompts, numbered paste parts |
| `/demo/mine-planning/` | Alternative exercise and separately selected prompts |
| `<exercise>/with/<change>/` | Same exercise with one selected fact or goal and all matching text files |
| `/docs/<document>/` | Project documents, such as the information model decisions |
| `/llms.txt`, `/sitemap.xml` | Discovery aids for assistants and search engines |

Every page contains its full text as static HTML. The home comparison uses native radios and CSS. The inline SVG template is shared with the three matching drilling cases. The exploration and harbour landscapes were generated for this project with OpenAI image generation and encoded as WebP. The map and diagrams are original SVG. Scenes are illustrations, with no real locations or data. JavaScript is used only for the copy buttons.

Identifiers in tables and headings (for example `NOW-F01`, `S22`, `Q19`, `FC-02`, `D14`) get stable fragment links, such as `/profiles/bc-mineral-exploration-permitting/#NOW-F01`, and mentions of them elsewhere link to their definitions.

## Build and preview locally

```sh
python -m pip install -r site/requirements.txt
python site/build.py --out _site --site-url http://localhost:8000/
python site/check.py _site
python -m unittest discover -s site
python -m http.server 8000 --directory _site
```

`--site-url` only affects absolute URLs (canonical links and the URLs written into the prompts). Links between pages are relative.

## Adding a profile

Create `profiles/<profile_id>/profile.md` with front matter like the existing profile's (`profile_id`, `title`, `profile_version`, `profile_status`, `jurisdiction`, `accountable_authority`, `publisher`, `sources_checked`, `next_review_due`). Other `.md` files in the same folder are published as its companion documents. The catalogue and `llms.txt` pick it up automatically. A journey must explicitly reference its identifier to include it in that journey. Use a lowercase hyphenated identifier matching its directory. Prefix new row IDs with the profile namespace. Keep reviewed sources in sources.md.

Add an optional plain-language guide in `site/overviews/<profile_id>.md` following the four questions in [this example](overviews/ca-fish-habitat.md). The first answer also introduces the catalogue card. Each answer ends with space-separated references to rows in that profile. A changed version or broken row reference fails the build. Review meaning manually before updating the version. These guides never enter prompts.

## Adding a journey

Create a Markdown file under `journeys/` with a stable `journey_id` matching its filename, `title`, `outcome`, `goal`, `status` (prototype or proposed), `order`, and optional comma-separated `profile_ids` from the independent profile catalogue. Write the overview in the Markdown body. The generator creates catalogue cards and a detail page; references are validated and catalogues remain independent.

The existing mining journey uses `demo: mining`. Future illustrations have no demo and must not claim that profiles have been created for them. Adding another working demonstration requires explicit scope approval and a scenario/prompt design, not a new application or copied profile content.

## Adding an exercise to the active journey

The primary exercise keeps the stable /demo/ route. For an alternative, add a slug to the journey's comma-separated `cases` and a matching file in `journeys/cases/`. Use the [planning record](../journeys/cases/mine-planning.md) as a guide. Include exercise, objective, progress, next, profile_ids, a quoted scenario and two lists. Use optional level-three headings to group local changes. Each change answer may reference identifiers from selected records only. The bold label is the CEO’s input. Keep it self-contained and free of hints. Each choice gets a static subdirectory using its lower-case label with non-alphanumeric runs replaced by hyphens. Changing a label changes this link. Check any links from the tour. These alternate states stay out of the discovery sitemap. The site trades a few megabytes of generated output for reliable Back, reset, links, manual selection and download without client state. Both prompts include only this one update in addition to the original exercise. Keep citations in parentheses, separate from the prose.

The generator packs the full text into numbered files of at most 12,000 characters across document boundaries, preferring whole lines. The copy buttons slice the same static prompt by Unicode code point. Download links work without JavaScript. The checker compares both the linked parts and their copy ranges against the full prompt. The application does not fetch referenced files at runtime. The shared prompt instructions assume a fictional CEO and require separate review before use in other domains.

The source-preservation and selection checks run using Python 3.12 and the existing requirements. For the independent Node experiment see [verification instructions](../docs/publication.md). No Node dependency, keys or experiment code enter the static build.

## Where the content comes from

| Site content | Source |
|---|---|
| Profiles and companions | `profiles/*/*.md` |
| Catalogue entries | Front matter of each `profile.md` |
| Journey catalogues and detail pages | `journeys/*.md` |
| Scenario and goal in each prompt | Selected exercise’s *Demonstration scenario* and objective |
| Local changes and suggested inputs | *What changes?* and *Things to try* in that exercise only |
| Profile and sources text in the fallback prompt | `profile.md` and `sources.md`, verbatim |
| Prompt instructions | [`prompts/`](prompts) |
| Landing, about and demonstration page copy | [`templates/`](templates) |

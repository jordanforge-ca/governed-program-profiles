# Agent instructions

Guidance for AI assistants working in this repository.

## Project

Independent research and demonstration of **Governed Program Profiles**, a proposed common design for reducing coordination costs across government, businesses and other independent organizations, using program profiles and trusted information exchange. Start with the objective and the assistance of the person’s or business’s choice; government is a participant, not the owner of the journey. The first use case is a junior copper exploration company seeking authorization to start exploratory drilling in British Columbia, composed from independent Mineral Titles and exploration permitting profiles. See `README.md`.

## Rules

- Use public, authoritative sources only. Cite each one with its URL and the date it was checked.
- Label every claim as **existing**, **proposed**, or **assumption**. Never describe a proposed capability as if it exists today.
- Never invent laws, programs, requirements, timelines, statistics, or citations. If something is unknown, say so.
- Do not add confidential information, private research documents, or nonpublic government material.
- Do not use government logos, branding, or anything that implies endorsement.
- Profiles describe a program's public interface, not its internal workflows, staffing or systems (encapsulation; see `docs/information-model-decisions.md`, D00).
- Each program keeps its own legal authority and decisions. Do not describe an AI assistant or profile as making or approving a program decision.
- Content is licensed CC BY 4.0 (see `LICENSE`). Code in `site/` and `.github/` is licensed Apache-2.0 (see `LICENSE-CODE`). Only add third-party material that is compatible with that licence and properly attributed.
- Use Markdown, branches, and pull requests for substantive changes. Do not merge without the owner's approval.

## Website

- `site/build.py` generates the GitHub Pages site from the Markdown in `profiles/`, `journeys/` and `docs/`. Edit the Markdown, never generated HTML; `_site/` is not committed.
- Keep disclaimers very light: the site says only that it is a research project using public material. Do not add repeated "not official / not affiliated / not endorsed" declarations.

- Keep Journeys and Program Profiles independent first-class learning paths. Journey records refer to profiles by stable identifier; never duplicate or embed canonical profile content in a hand-maintained journey. The mining demonstration explicitly selects the profiles it uses. Its scenario and suggested situations live in the journey record; evaluation answer keys stay out of the prompt.
- Follow [the learning experience design](docs/learning-experience.md). Lead with economic value and the real-world objective, then the common pattern. Keep the prototype profile and self-contained demonstration easy to reach. Technical and evaluation details belong in supporting material.
- Future journey illustrations may describe their objectives, but do not imply substantive profiles or working demonstrations have been built.

## Not yet in scope

Do not create, without explicit direction:

- substantive Governed Program Profiles beyond the authorized prototypes in `profiles/bc-mineral-exploration-permitting/` and `profiles/bc-mineral-titles/` (authorized by the owner in issue 7, December 2026)
- application code
- deployment infrastructure or CI/CD, beyond the static GitHub Pages website in `site/` and its workflow (authorized by the owner, December 2026)
- cryptographic implementations

## Issue 14 scope exception (December 2026)

The owner authorizes additional sourced Mine to Market profiles, journey and
static site improvements, and a separable local publication experiment with
upstream libraries, disposable test keys and minimal tests. Keep experiment code
under site/ (Apache-2.0), outside the generated site. No custom cryptography,
production services, secrets, real transactions, deployment or merge. Housing
and care remain research plans. See docs/portfolio.md for scope and evidence.

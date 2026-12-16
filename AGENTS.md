# Agent instructions

Guidance for AI assistants working in this repository.

## Project

Independent research and demonstration of **Governed Program Profiles**, a proposed concept for enabling AI-assisted service journeys across government programs. The first use case is a junior copper exploration company seeking authorization to start exploratory drilling in British Columbia. See `README.md`.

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

- `site/build.py` generates the GitHub Pages site from the Markdown in `profiles/` and `docs/`. Edit the Markdown, never generated HTML; `_site/` is not committed.
- The site must keep identifying itself as independent Jordan Forge research, not a government publication.

## Not yet in scope

Do not create, without explicit direction:

- substantive Governed Program Profiles beyond the authorized prototype in `profiles/bc-mineral-exploration-permitting/`
- application code
- deployment infrastructure or CI/CD, beyond the static GitHub Pages website in `site/` and its workflow (authorized by the owner, December 2026)
- cryptographic implementations

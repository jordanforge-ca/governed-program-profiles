# Governed Program Profiles

A research and demonstration project exploring **the economics of coordination**: how trusted digital infrastructure could lower the cost of getting things done across government, businesses and other independent organizations.

> A research project using public material.

## The ambition

What if British Columbia became the easiest place in the world to develop a mine responsibly? Reduce the cost of coordination, start with mining, and build for the whole economy.

People and businesses start with an objective, not an administrative process. They can work independently, get help from a person or an AI assistant, or ask a trusted representative to act for them. **Flatten government, not people's lives:** make government easier to interact with as one participant in a wider ecosystem, rather than build every end-to-end journey into a central one-stop shop.

## The proposed common pattern

- **Governed Program Profiles:** each accountable organization publishes a description of its public interface: what it does, what evidence it accepts, what it provides and how to interact with it.
- **Trusted information exchange:** with permission, organizations could check facts at their source or verify evidence and reuse it wherever accepted.
- **Verifiable history:** tie a release to its publisher and distinguish historical integrity from current validity.

Organizations retain their own systems, authority and decisions. The research tests whether independent people, AI assistants and services can help compose journeys around individual circumstances without owning the underlying programs. The model is proposed, not an existing service, policy or standard.

## Journeys and program profiles

Journeys express a person's or business's objective; profiles are independent reusable building blocks. See the [journey source records](journeys/) and the [learning experience design](docs/learning-experience.md).

- **Mine to Market — economic growth.** The initial fictional junior copper explorer wants to start exploratory drilling. The drilling exercise combines Mineral Titles, Notice of Work permitting, BC water use and a conditional federal fish and habitat question. A separate design exercise compares BC and federal assessment entry and revisits the fish evidence. Construction, operation and international sales remain future work.
- **Secondary Suite — housing supply.** A future illustration of legal rental-suite development; no demonstration built.
- **Aging at Home — independent living.** A future illustration of helping people remain safely at home with support; no demonstration built.

## Existing versus proposed

Every document in this repository keeps these separate:

| Label | Meaning |
|-------|---------|
| **Existing** | A capability, law, program, or system that exists today, cited to a public authoritative source with the date it was checked |
| **Proposed** | A future capability this project is exploring, including Governed Program Profiles themselves |
| **Assumption** | Something believed but not yet verified |

Never describe a proposed capability as if it already exists.

## Starting public sources

For dated reviews and precise legal locators use the source registers under each profile. These general entry points are for further research.

- [Mineral exploration and mining](https://www2.gov.bc.ca/gov/content/industry/mineral-exploration-mining), Province of British Columbia
- [Mining life cycle and permitting](https://www2.gov.bc.ca/gov/content/industry/mineral-exploration-mining/permitting), Province of British Columbia
- [Mineral Tenure Act](https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96292_01), BC Laws
- [Mines Act](https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96293_01), BC Laws
- [Health, Safety and Reclamation Code for Mines in British Columbia](https://www2.gov.bc.ca/gov/content/industry/mineral-exploration-mining/health-safety/health-safety-and-reclamation-code-for-mines-in-british-columbia), Province of British Columbia
- [Declaration on the Rights of Indigenous Peoples Act](https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/19044), BC Laws
- [Mineral Titles Online](https://www.mtonline.gov.bc.ca/), Province of British Columbia

## Working approach

- Markdown is the working format.
- Git keeps the history; substantive changes go through branches and pull requests.
- Claims cite public, authoritative sources, with the date each was checked.

## Current status

One prototype profile (version 0.2.1) was accepted as the research baseline (PR 2):

- [Mineral and Coal Exploration Permitting (Mines Act Notice of Work)](profiles/bc-mineral-exploration-permitting/profile.md), with its [sources](profiles/bc-mineral-exploration-permitting/sources.md), [future-capabilities companion](profiles/bc-mineral-exploration-permitting/future-capabilities.md), [AI evaluation questions](profiles/bc-mineral-exploration-permitting/evaluation-questions.md) and [protocol](profiles/bc-mineral-exploration-permitting/evaluation-protocol.md) and [open questions](profiles/bc-mineral-exploration-permitting/open-questions.md).

A second profile, revised after design review (issue 7, PR 8), tests composition across independently governed programs:

- [Mineral Titles (Mineral Tenure Act claims and Free Miner Certificates)](profiles/bc-mineral-titles/profile.md), version 0.1.1, with its [sources](profiles/bc-mineral-titles/sources.md), [open questions](profiles/bc-mineral-titles/open-questions.md) and [future-capabilities companion](profiles/bc-mineral-titles/future-capabilities.md).

Additional research prototypes await review. They use dated legislation and public guidance. See each register for the provisions checked and limits.

- [Short-term water use and stream changes](profiles/bc-water-use/profile.md) v0.1.0 · [sources](profiles/bc-water-use/sources.md) · [questions](profiles/bc-water-use/open-questions.md)
- [BC environmental assessment entry for mineral mines](profiles/bc-mine-assessment/profile.md) v0.1.0 · [sources](profiles/bc-mine-assessment/sources.md) · [questions](profiles/bc-mine-assessment/open-questions.md)
- [Fish and fish habitat authorizations](profiles/ca-fish-habitat/profile.md) v0.1.0 · [sources](profiles/ca-fish-habitat/sources.md) · [questions](profiles/ca-fish-habitat/open-questions.md)
- [Federal impact assessment planning for metal mines](profiles/ca-impact-planning/profile.md) v0.1.0 · [sources](profiles/ca-impact-planning/sources.md) · [questions](profiles/ca-impact-planning/open-questions.md)

The prototype compares a route built into a portal with help assembled around a changing plan. Switch a fictional creek crossing on the map or narrow the goal to checking title. Each of the 22 local changes opens a matching, resettable prompt. Only the changed fact or objective carries over from the comparison. The site supplies the original brief and the exercise’s complete selected records.

Try the [drilling scenario](journeys/mine-to-market.md) or [mine planning scenario](journeys/cases/mine-planning.md). The [cross-profile rubric](docs/mine-to-market-evaluation.md) stays separate from the prompts. A historical partial run covers the original pair only. The expanded prompts have been checked locally, without external assistant evaluation.

Read the [dependency map](docs/portfolio.md), [model decisions](docs/information-model-decisions.md), [evidence and market connections](docs/evidence.md) and [offline publication experiment](docs/publication.md). Issue 14 authorizes the optional experiment under site/experiment using existing libraries and ephemeral fictional keys. The site remains static. There is no live exchange, government verification, signing of public profiles, transaction or production service.

## Website

The profiles are published as a static website at <https://profiles.jordanforge.ca/>, with an executive learning experience, independent journey and program profile catalogues, and self-contained copyable prompts for a general-purpose assistant. Short URL-based prompts are experimental because direct AI retrieval was unsuccessful in initial tests. Every page is generated from the Markdown in this repository; see [`site/README.md`](site/README.md).

## License

The contents of this repository are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE).

The website generator in [`site/`](site/) and the workflow in [`.github/`](.github/) are code, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). See [`LICENSE-CODE`](LICENSE-CODE). Profile content published on the website remains under CC BY 4.0.

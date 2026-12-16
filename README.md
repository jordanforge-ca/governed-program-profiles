# Governed Program Profiles

An independent research and demonstration project exploring **Governed Program Profiles** as a way to enable AI-assisted service journeys that cross several government programs.

> **Independent work.** This project is not affiliated with, endorsed by, or published on behalf of the Government of British Columbia or any other government. It uses only public sources and contains no confidential information or government branding.

## The idea

People and businesses often need to work with several independently accountable programs to reach one real-world goal. Each program has its own legal authority, eligibility rules, evidence requirements, and processes.

A **Governed Program Profile** is a *proposed* concept: a published, machine-readable description of a program that its accountable authority maintains. A profile might describe:

- what the program is for and the legal authority behind it
- what a person or business needs to provide, and why
- what evidence the program accepts, and from whom
- what decisions the program makes, and who is accountable for them
- how the program relates to other programs in a larger journey

The research question is whether such profiles could let AI assistants help people navigate across programs accurately and accountably, while each program keeps its own authority and decisions.

Governed Program Profiles are a proposed concept for exploration. They are not an existing government capability, standard, or policy.

## Initial use case

A **junior copper exploration company** wants authorization to start exploratory drilling in British Columbia.

The journey crosses several areas, including mineral tenure, mines permitting, health and safety, reclamation, and engagement with Indigenous peoples. The project will map this journey from public sources before proposing anything.

## Existing versus proposed

Every document in this repository keeps these separate:

| Label | Meaning |
|-------|---------|
| **Existing** | A capability, law, program, or system that exists today, cited to a public authoritative source with the date it was checked |
| **Proposed** | A future capability this project is exploring, including Governed Program Profiles themselves |
| **Assumption** | Something believed but not yet verified |

Never describe a proposed capability as if it already exists.

## Starting public sources

These are starting points only. They have not yet been reviewed for this project.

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

One prototype profile (version 0.2.1) is in review for prototype acceptance:

- [Mineral and Coal Exploration Permitting (Mines Act Notice of Work)](profiles/bc-mineral-exploration-permitting/profile.md), with its [sources](profiles/bc-mineral-exploration-permitting/sources.md), [future-capabilities companion](profiles/bc-mineral-exploration-permitting/future-capabilities.md), [AI evaluation questions](profiles/bc-mineral-exploration-permitting/evaluation-questions.md) and [protocol](profiles/bc-mineral-exploration-permitting/evaluation-protocol.md) and [open questions](profiles/bc-mineral-exploration-permitting/open-questions.md).
- [Information model decisions](docs/information-model-decisions.md) records how the profile is structured and why.

The profile is unofficial. There is no application code or cryptographic implementation.

## Website

The profiles are published as a static website at <https://jordanforge-ca.github.io/governed-program-profiles/>, with an executive introduction to the demonstration, a profile catalogue and a copyable demonstration prompt for ChatGPT, Microsoft Copilot or a similar assistant. Every page is generated from the Markdown in this repository; see [`site/README.md`](site/README.md).

## License

The contents of this repository are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE).

The website generator in [`site/`](site/) and the workflow in [`.github/`](.github/) are code, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). See [`LICENSE-CODE`](LICENSE-CODE). Profile content published on the website remains under CC BY 4.0.

# Executive learning experience

**Status:** research design direction; proposed operating model, prototype.

## Editorial purpose

The economics of coordination is the strategic proposition. Responsible mine development provides the initial case for reducing the cost of coordination, improving productivity and enabling inclusive participation in the economy. The site complements an executive learning experience rather than functioning as a government portal or technical specification.

Start with what someone wants to accomplish. Discover possibilities, understand requirements, connect with the right organizations, adapt as circumstances change, and help them get to the end of the job. People can act independently, receive assistance from a person or AI, or choose a trusted representative.

**Flatten government, not people's lives.** Government is an important participant in an open ecosystem that includes businesses, Indigenous Nations, professionals, independent reviewers, buyers and other organizations. The broader purpose is not just more efficient government delivery. In the proposed pattern, organizations publish their public interfaces as governed program profiles and exchange trusted information where appropriate, with permission and acceptance. Each organization retains its own decision-making authority. No single portal needs to own or prescribe every journey.

## Home page: mental model and pathway

The home page keeps the hero and economic proposition, then teaches in two compact steps.

1. **A loop, not a workflow.** A real-world objective, assistance of the person's choice, independent organizations that decide (through program profiles and, as a proposed capability, trusted information exchange), and results or changed circumstances that return to the person to adapt the next step. Assistance never makes a program's decision.
2. **A Mine to Market roadmap.** Six opportunities show the ambition at a glance. Status is always stated in words with a distinct shape, never colour alone: existing BC foundation (not integrated here), available in the research prototype (two exercises sharing a federal profile), and future extension (illustrative, not a commitment). Detail on profiles, credentials and sources sits behind native `details` elements, so it is keyboard operable and works without JavaScript.

Secondary Suite and Aging at Home remain visible as future journey illustrations below the roadmap.

## Information architecture

| Experience | Purpose |
|---|---|
| Home | Lead with the ambition, economic proposition and simple mental model. Provide immediate paths to the prototype profile and AI journey. |
| Journeys | Real-world objectives. Mine to Market is the active illustration (drilling preparation and an alternative BC and federal planning exercise); Secondary Suite and Aging at Home are future illustrations with no working demonstrations. |
| Program Profiles | Independent, reusable descriptions, browsable without following a journey. Profiles are authoritative only if published and governed by the accountable organization; this repository publishes prototype examples. |
| Demonstration | An executive can copy a self-contained prompt and paste it into their preferred AI conversation. Concise questions, progressive disclosure, honest uncertainty, assistance and human alternatives. |
| About and supporting documents | Governance, sources, evaluation, future capabilities and technical details, available through progressive disclosure. |

Journey source records are in `journeys/`. Their explicit references to profile IDs make selection and reuse independent of the order in which profiles are published. Do not add an unrelated profile to an existing demonstration automatically.

## Evidence and limitations

The first profile, Notice of Work v0.2.1, is the accepted research prototype. An initial self-contained prompt test in Copilot began a guided conversation; this is not the formal evaluation. Direct retrieval from the published pages failed in initial ChatGPT and work Copilot tests. Expose the self-contained prompt as the main path and the shorter URL-based prompt as an experiment. Neither prompt performs a real transaction or independently verifies an official record.

The Mineral Titles profile v0.1.1 was the first test of composition. The owner ran part of the original pair's [cross-profile evaluation](mine-to-market-evaluation.md). External evaluation of both expanded prompts remains pending. Live discovery and trusted exchange are future research. The offline publication proof uses fictional files and no authority credentials.

## Acceptance lens

Can a senior visitor understand why the approach matters, explore an actual profile, and start the demonstration without reading technical explanations or uploading files? Can a future journey reuse the same profile without duplicating it? Who might not be reached by this experience, and what human or non-digital assistance should the proposed ecosystem accommodate?

## Issue 14 design notes · 23 December 2026

**Proposed design, implemented in this prototype.** In the first minute keep the economic question and show how moving three sites changes the next conversation. Follow the loop immediately with the status roadmap. One survey branching to several uses illustrates why an independent service might join. The three disclosure questions introduce program descriptions, reusable evidence and continuity separately. The home page now links to the catalogue through navigation and the first disclosure instead of repeating every program card as the collection grows.

In five minutes choose a goal, see the team's starting point, change a fact and follow the cited handoff. A person can use this with a colleague or by phone without an AI account. The local choices are independent examples. They do not save a case or run an eligibility engine. Larger-mine planning starts a new conversation to avoid carrying an assumed drilling result forward.

**Existing prototype.** The larger exercises group changes by question so readers can compare an existing crossing with one added later, or a mine just below the provincial threshold with one at it. The Continue link skips directly to the prompt. Keep full records with source registers, even though that makes the drilling prompt long. Numbered downloads and optional copy buttons address per-message limits. A shorter total context still requires a different approach.

For deeper reading, each short answer links to its source rows. Version checks catch stale guides, but reviewers must still assess wording. Native disclosures let a reader open the legal record and provenance without losing the original Markdown. Wide legal tables remain horizontally scrollable to preserve the relationships among conditions, exceptions and sources. Read the [evidence map and research priorities](portfolio.md) for the scope decisions.

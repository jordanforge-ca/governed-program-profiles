# Executive learning experience

**Status:** research design direction; proposed operating model, prototype.

## Editorial purpose

The economics of coordination is the strategic proposition. Responsible mine development provides the initial case for reducing the cost of coordination, improving productivity and enabling inclusive participation in the economy. The site complements an executive learning experience rather than functioning as a government portal or technical specification.

Start with what someone wants to accomplish. Discover possibilities, understand requirements, connect with the right organizations, adapt as circumstances change, and help them get to the end of the job. People can act independently, receive assistance from a person or AI, or choose a trusted representative.

**Flatten government, not people's lives.** Government is an important participant in an open ecosystem that includes businesses, Indigenous Nations, professionals, independent reviewers, buyers and other organizations. The broader purpose is not just more efficient government delivery. In the proposed pattern, organizations publish their public interfaces as governed program profiles and exchange trusted information where appropriate, with permission and acceptance. Each organization retains its own decision-making authority. No single portal needs to own or prescribe every journey.

## Home page: mental model and pathway

The home page keeps the hero and economic proposition, then teaches in two compact steps.

1. **A loop, not a workflow.** A real-world objective, assistance of the person's choice, independent organizations that decide (through program profiles and, as a proposed capability, trusted information exchange), and results or changed circumstances that return to the person to adapt the next step. Assistance never makes a program's decision.
2. **A Mine to Market pathway.** Six stages show the ambition at a glance. Status is always stated in words with a distinct shape, never colour alone: existing BC foundation (not integrated here), available in the research prototype (Mineral Titles and Notice of Work, shown as one demonstration), and future extension (illustrative, not a commitment). Detail on profiles, credentials and sources sits behind native `details` elements, so it is keyboard operable and works without JavaScript.

Secondary Suite and Aging at Home remain visible as future journey illustrations below the pathway.

## Information architecture

| Experience | Purpose |
|---|---|
| Home | Lead with the ambition, economic proposition and simple mental model. Provide immediate paths to the prototype profile and AI journey. |
| Journeys | Real-world objectives. Mine to Market is the active illustration (the prototype is limited to exploration-to-drilling and composes the Mineral Titles and Notice of Work profiles); Secondary Suite and Aging at Home are future illustrations with no working demonstrations. |
| Program Profiles | Independent, reusable descriptions, browsable without following a journey. Profiles are authoritative only if published and governed by the accountable organization; this repository publishes prototype examples. |
| Demonstration | An executive can copy a self-contained prompt and paste it into their preferred AI conversation. Concise questions, progressive disclosure, honest uncertainty, assistance and human alternatives. |
| About and supporting documents | Governance, sources, evaluation, future capabilities and technical details, available through progressive disclosure. |

Journey source records are in `journeys/`. Their explicit references to profile IDs make selection and reuse independent of the order in which profiles are published. Do not add an unrelated profile to an existing demonstration automatically.

## Evidence and limitations

The first profile, Notice of Work v0.2.1, is the accepted research prototype. An initial self-contained prompt test in Copilot began a guided conversation; this is not the formal evaluation. Direct retrieval from the published pages failed in initial ChatGPT and work Copilot tests. Expose the self-contained prompt as the main path and the shorter URL-based prompt as an experiment. Neither prompt performs a real transaction or independently verifies an official record.

The Mineral Titles profile v0.1.1 (composition pattern accepted in design review; final acceptance pending) is the first test of composition: the demonstration prompt bundles both profiles, and the journey record holds the shared scenario. A [cross-profile evaluation](mine-to-market-evaluation.md) is kept separate from the prompt; external assistant results are pending. Live discovery, verifiable publication histories and trusted information exchange are future capabilities to test. The site should never imply that authority has approved its content or that a government service is live.

## Acceptance lens

Can a senior visitor understand why the approach matters, explore an actual profile, and start the demonstration without reading technical explanations or uploading files? Can a future journey reuse the same profile without duplicating it? Who might not be reached by this experience, and what human or non-digital assistance should the proposed ecosystem accommodate?

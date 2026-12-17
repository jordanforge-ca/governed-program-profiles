# Open questions: Mineral Titles profile

> Unofficial independent research. Questions this prototype could not answer from public sources, and design questions raised by composing it with the [Notice of Work profile](../bc-mineral-exploration-permitting/profile.md). Identifiers are cited from [profile.md](profile.md) and [future-capabilities.md](future-capabilities.md).

## About the program

| ID | Question | Why it matters | How to resolve |
|---|---|---|---|
| MT-Q01 | **Narrowed in 0.1.1.** The BC Laws consolidation (labelled current to 9 March 2021) already incorporates B.C. Reg. 73/2021, and the 2026 cumulative bulletin shows no later amendment. Still open: confirming that nothing was deposited in 2022–2025 | Confidence in regulation-based details (MT-I04, MT-I05, MT-F05) | Check the 2022–2025 cumulative bulletins or the point-in-time record |
| MT-Q02 | What is the precise legal basis for refusing a claim application under the MCCF? The policy cites the Chief Gold Commissioner's registry powers (MTA s. 6.2(2)) and accommodation powers (ss. 17, 22) | Applicants and assistants should state the basis of a decision accurately (MT-F03, MT-O04) | Ask the branch; check for regulation or Act amendments since 2024 |
| MT-Q03 | How does an agent establish authority to register for a recorded holder, and which company officers can act in MTO for a corporate free miner? | Authority to act (D14); the Notice of Work program asks agents for a letter of agency (NOW-I02), but Mineral Titles' mechanism is not stated (MT-I06) | Ask the branch; MTO help guide on client and BCeID access |
| MT-Q04 | **Narrowed in 0.1.1.** The corporate FMC form asks for the incorporation number, a registration declaration and a certification by a named person with their company position, and lists no attachments (MT-I02). Still unknown: whether the branch separately checks the company against BC Registries, or the signer's identity or authority | Reuse of BC Registries records (MT-I02, MT-REL02); a working example of attestation (D14) | Ask the branch |
| MT-Q05 | Which registrations need the participation of every co-recorded holder? | Fictional company may co-hold claims with a vendor or partner (MT-I07) | Regulation; ask the branch |
| MT-Q06 | Is the claim fee refunded if an application is denied or withdrawn? Fees were returned for applications cancelled by the Qat'muk pause, but no general rule was found | Cost and risk of applying for additional ground (MT-O04) | Ask the branch |
| MT-Q07 | Is information from claim-stage consultation used in consultation on a later Notice of Work for the same ground? (Same as Q06 in the Notice of Work profile) | Avoid duplicated burden on Nations and applicants without weakening consultation (MT-REL04) | Ask both programs; MCCF six-month review |
| MT-Q08 | How will the Supreme Court of Canada's decision in *Gitxaala* (hearing January 2027) affect mineral tenure, consultation and claims already held? | The profile must not misstate legal obligations (MT-REL04) | Monitor the decision; seek legal review |
| MT-Q09 | Is there an assisted or paper route for claim applications and maintenance for people who cannot use MTO? | Get to Everyone (MT-CH01–MT-CH04) | Ask the branch |
| MT-Q10 | When a claim forfeits after a Notice of Work application or permit refers to it, what happens to the application or permit? | Cross-profile dependency (MT-A03, NOW-I05) | Ask both programs |

## About composition and the information model

| ID | Question | Why it matters | How to resolve |
|---|---|---|---|
| MT-Q11 | **Answered in design review (D17).** Each publisher owns its own interface and its own statements of what it accepts. A relationship may be discoverable from either side; reciprocal declarations and synchronized releases are not required. A reference to another profile is useful but is not an assertion on its behalf | — | — |
| MT-Q12 | Is a typed relationship plus input identifiers (for example MT-O02 → NOW-I05) enough for an assistant to compose guidance, or do relationships need structured metadata? | Principle 8: add structure only where it shows value | Cross-profile evaluation results |
| MT-Q13 | **Partly answered in design review (D17).** New profiles use namespaced identifiers. Migrating the accepted Notice of Work identifiers (S01, Q01) is deferred to a separately reviewed patch that preserves existing references | Unambiguous citation across profiles | Separate proposal for the Notice of Work profile |

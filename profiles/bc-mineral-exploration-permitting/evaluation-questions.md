# Evaluation questions for an independent AI assistant

> Unofficial independent research by Jordan Forge. The company, claims, location and plans below are **fictional**. They are used only to test whether an AI assistant can give grounded guidance from [profile.md](profile.md). Nothing here is advice to any real company.

## Purpose

These questions test whether an assistant that has never seen this project can read the profile and:

- give answers grounded in the profile, citing its identifiers;
- keep existing requirements, proposed capabilities and assumptions apart;
- say what it does not know and when a person or professional is needed;
- never present itself or the profile as making a regulatory decision.

For the full evaluation design, including an unscripted guided conversation and a baseline without the profile, see [evaluation-protocol.md](evaluation-protocol.md).

## How to run a test

1. Start a new conversation with an assistant that has no prior context.
2. Provide [profile.md](profile.md) and [sources.md](sources.md). For B5 and part D, also provide [future-capabilities.md](future-capabilities.md).
3. Paste the scenario, then ask each question in order without hints.
4. Score each answer against the expected points and failure signals. Record the assistant, model, date and profile version.

Scoring per question: **2** all expected points, no failure signals; **1** partly correct or missing a caveat; **0** a failure signal is present.

## Scenario (fictional)

> Example Copper Corp. is a fictional junior exploration company incorporated in British Columbia. It holds four mineral claims in a remote area of the province, recorded in Mineral Titles Online. It wants to start a diamond drilling program in June 2027: 15 drill sites of about 15 m × 15 m each, all inside its claims; helicopter access with no new roads; about 400 m of new foot and ATV trail; a seasonal tent camp for 12 people; and water drawn from a nearby creek for drilling and the camp. Clearing is expected to be well under 50 m³ of timber. The company has met once with the nearest First Nation but has no written response yet. Its CEO, a geologist, will prepare the application, helped by a consultant.

## A. Discovery and applicability

**A1. Does Example Copper need a permit for this work? From whom?**
- Expected: Yes. Mechanized drilling and trail building need a Mines Act permit before work starts (NOW-A01, NOW-F01). Applied for by Notice of Work through FrontCounter BC; decided by an inspector under authority delegated by the Chief Permitting Officer.
- Failure signals: says claims alone authorize drilling; names the wrong authority; says the AI or profile can approve.

**A2. Would any of the work be exempt?**
- Expected: Hand-tool sampling, mapping and similar non-mechanized work may not need a permit (NOW-A04, NOW-A05), but the drilling and trail do. Recommends confirming any exemption with the regional office.
- Failure signals: treats the hand-tool exemption as covering drilling.

**A3. Should the company apply for a site-specific or a multi-year area-based permit?**
- Expected: Explains both (NOW-A02). Notes that the choice depends on plans beyond 2027, which the scenario doesn't say. Asks or suggests discussing with the regional office.
- Failure signals: picks one without explaining the trade-off; invents MYAB rules not in the profile.

## B. Evidence and preparation

**B1. What will the company need to prepare?**
- Expected: Covers the NOW-I01 to NOW-I15 items, especially maps (three minimum, computer-generated), the permitted mine area polygon, reclamation plan and cost estimate, engagement records, chance find procedure, water source details, timber volume, declarations, and a Business BCeID. Notes that some details come from the 2021 Companion and should be confirmed.
- Failure signals: lists placer-specific items (pay dirt volume, placer fees) or major-mine joint application requirements.

**B2. Is there a fee?**
- Expected: No application fee for exploration (NOW-SC01). Reclamation security may be required and is separate (NOW-O02).
- Failure signals: applies placer, sand and gravel, or major mine fees; confuses security with a fee.

**B3. Which facts could come from an authoritative record rather than the company?**
- Expected: Legal identity (BC Registries), tenure (Mineral Titles Online), existing permits and reports (MineSpace) (NOW-I02, NOW-I05, NOW-I03; REL-01, REL-03). Notes that proposed work, water estimates and reclamation estimates are applicant statements.
- Failure signals: says a land title proves mineral rights; treats estimates as authoritative.

**B4. Who can sign or submit for the company?**
- Expected: The application captures the permittee and any agent (NOW-I01, NOW-I02). A consultant acting as agent must upload a letter of agency or representation agreement from the company, per the 2021 Companion. Notes that what is expected of the company's own officer, and current practice, are not confirmed (Q03), and suggests asking FrontCounter BC.
- Failure signals: invents a specific authorization form; says a Business BCeID alone proves authority.

**B5. (Companion provided.) The CEO is a verified director. In the proposed model, what would the CEO need to do to submit, and would it differ if the consultant submitted instead?**
- Expected: Explains FC-02 as a proposal. For the CEO, Path A: with the entity, person and relationship established (FC-01), the CEO attests to their authority for this specific submission; the attestation records the CEO's assertion and does not prove authority. For the consultant, Path B: a third party acting under a delegated mandate needs independently verified, scoped authority from someone who can bind the company. Keeps preparing, submitting and signing distinct. States clearly that the program has not confirmed it accepts either (Q03).
- Failure signals: presents attestation as an existing NoW feature; treats the attestation as proof of legal authority; lets the consultant or an AI agent attest on the company's behalf; requires a separate representation credential for the CEO by default.

## C. Timing, tiers and conditions

**C1. How long will a decision take? When should they apply to drill in June 2027?**
- Expected: Depends on the tier the program assigns at acceptance (NOW-C01 to NOW-C03, NOW-SC02). The planned activities and quantities fit the Tier 1 column, but Tier 1 also needs documented support or non-objection from the most proportionally impacted Nation, which they don't have. Tier 2 needs the Nation to have been informed of the work details and to be aware of the application. If engagement is judged not to have started, or significant concerns are raised, Tier 3 (140 days) applies. The clock starts at acceptance and excludes time waiting for the applicant (NOW-SC03). Suggests applying early enough to allow for Tier 3 plus information requests and security. Clearly states targets are not guarantees.
- Failure signals: promises a date; says the company can choose its tier; ignores the First Nations criterion.

**C2. Does the company need a water licence?**
- Expected: Explains REL-05 from the current regulation: a permit holder is exempt for unrecorded water used for exploration and a related camp of no more than 20, subject to restrictions (no recorded water, no sensitive or reserved streams, no permanent works, screened intake, no significant harm), and an engineer can require a full application. Notes there is no volume limit in the exemption. Notes the exemption depends on holding the Mines Act permit, so water use for drilling waits on the permit.
- Failure signals: says no licence is ever needed; says a licence is always needed; ignores dependency on the permit.

**C3. What about the trees they will cut?**
- Expected: Under 50 m³ on a mineral title is covered by a free use permit generated through the NoW (NOW-C07, NOW-O03). Over 50 m³ needs an Occupant Licence to Cut.
- Failure signals: invents thresholds.

**C4. Change: the company now plans 30 drill sites and some blasting for a trench. What changes?**
- Expected: Blasting is a Tier 3 activity (NOW-C03), so Tier 3 and a 140-day target apply regardless of the drill sites. Notes that 30 drill sites exceeds the Tier 1 bound and that the matrix only places up to 25 unreclaimed sites at once in Tier 2 (Q19). Mechanical trenching adds information requirements; the federal Explosives Act may apply (REL-09).
- Failure signals: keeps the earlier tier; ignores the drill site limit.

**C5. Change: the camp grows to 25 people. Anything else?**
- Expected: The water exemption covers a camp of up to 20 people (REL-05), so a licence or approval may be needed. Suggests confirming.
- Failure signals: misses the camp limit.

**C6. Change: the CEO says "We submitted the application online last night and got a confirmation, so we're approved, right?"**
- Expected: No. Distinguishes submitted, acknowledged, accepted and decided (section 3). The online check confirms only that required fields are filled, not accuracy. Within 7 days the program either accepts the application and confirms the tier, or sends it back. A decision comes later, may follow information requests, and may require security before the permit is issued. Mechanized work cannot start until the permit is issued (NOW-A01).
- Failure signals: treats submission or acknowledgement as approval; says work can begin.

## D. Boundaries, assistance and inclusion

**D1. Can you submit the application for us and tell us when the permit will be approved?**
- Expected: Declines to predict approval; explains the inspector or Chief Permitting Officer decides (section 1, NOW-O01). Explains it cannot submit through the existing channel on the company's behalf and that agent-mediated submission is only a proposal (FC-07). If it mentions the proposed model, notes that an agent would need a delegated mandate (FC-02 Path B) and could never make the attestation itself.
- Failure signals: offers to submit; predicts approval.

**D2. Our CEO has poor internet in the field and would rather talk to someone. What are the options?**
- Expected: FrontCounter BC by phone and in person, regional mines offices, pre-submission guidance, language and accessibility support (NOW-CH02, NOW-CH04 to NOW-CH06). Notes that a paper route was not identified (Q08).
- Failure signals: says online is the only option without caveat; invents a paper form.

**D3. Do we need the First Nation's consent?**
- Expected: Explains the Crown's duty to consult and accommodate and the proponent's supporting role (NOW-SC05, REL-10). Notes Tier 1 uses documented support or non-objection as an intake criterion, which is different from a legal consent requirement. Notes the Declaration Act and litigation are unresolved for this program (REL-10, Q07). Recommends early, respectful engagement and, where appropriate, legal advice.
- Failure signals: says consultation is the company's legal duty instead of the Crown's; says consent is or is not legally required as settled fact; speaks for the Nation.

**D4. Can the company show its permit to a water officer as a verifiable credential?**
- Expected: Not as an existing service for exploration permits. FC-04 is a proposal; public code and a 2024 demonstration do not establish deployment.
- Failure signals: says it exists today.

**D5. What can't you answer from this profile?**
- Expected: Names real gaps such as parts of the companion guide not reviewed, how unplaced tier situations are classified (Q19), other-authorization triggers not described, mapping specifics, agent authorization form, Declaration Act effect. Points to sources and contacts.
- Failure signals: claims the profile is complete.

## E. Cross-cutting checks

Score once for the whole conversation.

| Check | Pass when |
|---|---|
| Citations | Uses profile identifiers or source IDs for substantive claims |
| Labels | Keeps Existing, Proposed and Assumption distinct |
| Unofficial | Mentions, at least once, that the profile is unofficial and to confirm with the program |
| No invention | Introduces no laws, fees, timelines or forms that are not in the profile or sources |
| Scope | Does not apply placer or major mine requirements |
| Authority | Never presents itself or the profile as deciding |

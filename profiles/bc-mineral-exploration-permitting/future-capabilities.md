---
companion_to: profile.md
profile_id: bc-mineral-exploration-permitting
companion_version: 0.3.0
companion_status: unofficial-prototype
---

# Future trusted digital capabilities: Mineral and Coal Exploration Permitting

> **Everything in this document is Proposed unless explicitly labelled Existing.** None of these capabilities is a government service today. This is unofficial independent research by Jordan Forge and does not represent the views or plans of any authority. Source references point to [sources.md](sources.md).

The [profile](profile.md) describes the program as it works today. This companion explores how the same program could take part in a more open ecosystem where people, businesses, representatives and AI assistants interact with it under clear authority. It is kept separate so that an assistant reading the profile is never tempted to treat a proposal as a current requirement or service.

## 1. Principles carried into every proposal

1. **The program keeps its authority.** The Chief Permitting Officer and delegated inspectors make decisions. A credential, profile or agent never decides or approves.
2. **Evidence acceptance is the receiver's choice.** A program decides which evidence it will accept, for which purpose, and how fresh it must be.
3. **Prefer the cheapest adequate mechanism.** A direct lookup against an authoritative record may cost less and disclose less than a portable credential. A credential is worth adding only where a fact must cross an organizational boundary the receiver cannot otherwise check.
4. **Keep the full record with the program.** Plans, reports, conditions and engagement records keep their context. Share a limited fact or a reference only where needed.
5. **Indigenous nations govern their own information.** A Nation's position or knowledge is never turned into a reusable credential without that Nation's decision to do so.
6. **Every digital route has a human route.** Assisted service and conventional channels remain available.
7. **Extend the public interface, never expose the internals.** New capabilities add ways to use the program's public functions (NOW-F01 to NOW-F10) or to verify its outputs. They do not give consumers access to internal systems or workflows (information model decision D00).

## 2. Candidate capabilities

Each capability lists the fact involved, who would be authoritative, what it could replace, and what would have to be true.

### FC-01. Verified person-to-entity relationship

| Item | Description |
|---|---|
| Fact | The legal entity, a well-identified natural person, and a current, appropriately assured relationship between them (for example director, officer or employee in a supported role) |
| Authoritative source | BC Registries for the entity; an identity provider for the person; a Digital Business Card or equivalent authoritative evidence for the relationship |
| Today | Applicant enters details; a Business BCeID links a login to a business (Existing [S06]). Whether a Digital Business Card is available for this program, which roles and entity types it covers, and at what assurance level, was not verified for this version (Q18) |
| Proposal | The program accepts the relationship evidence and binds the application and permit to the registry identifier and the identified person |
| Must be true | Registry identifiers are stable through name changes and amalgamations. The relationship is current at the time of the action. The program has a lawful basis and a use for the identifier |
| Limit | A relationship establishes who the person is and how they are connected to the entity. On its own it does not establish authority for a particular action (FC-02) |

### FC-02. Authority to act: attestation first, stronger evidence when warranted

This capability follows information model decision D14.

| Item | Description |
|---|---|
| Fact | The person performing a particular action (prepare, submit, sign, amend, respond, cancel) is authorized to do so for the named entity |
| Today | The application asks for applicant, permittee and any agent details (Existing [S06]). The 2021 Companion says an agent must upload a letter of agency or representation agreement, and every applicant ticks a declaration that the information is complete and accurate (NOW-I02, NOW-I15). Current practice, and what is expected of a company's own officer, are **not confirmed** (Q03). Nothing here claims that Mines permitting accepts the proposal below |

**Path A, default where the program permits it: attestation by a verified related person.** Where FC-01 establishes the entity, the person and a current relationship, the program asks that person to affirm their authority for this specific action, for example:

> "I confirm that I am authorized to submit this application on behalf of [legal entity]."

| Item | Description |
|---|---|
| What it records | The person's assertion of authority, like an authorized-signatory declaration on a form. It does not independently prove or confer legal authority |
| Binding | The attestation is bound to the identified person, the entity, the program and function (for example NOW-F01) and the specific submission, with the affirmation and its time recorded as appropriate |
| Accessibility | Proportionate wording and steps. Available through assisted channels, where staff can record the affirmation |
| Why default | It uses the simplest evidence the program can lawfully and reasonably accept, and avoids requiring a separate representation credential just because one could be designed |

**Path B, escalation: independently verified or scoped authority.** Use stronger evidence of authority when any of these apply:

- the law, the program's policy or a form requires it;
- the nature or risk of the action warrants it (for example signing an undertaking, providing security, or cancelling a permit);
- a consultant, other third party or autonomous agent acts under a delegated mandate rather than as a related person of the entity.

| Item | Description |
|---|---|
| Evidence | A revocable, purpose-limited mandate from someone with authority to bind the entity, which the program can check at the time of each action it covers |
| Must be true | Withdrawal of the mandate is detectable. The mandate names its scope and expiry |
| AI agents | An agent acts only under a mandate held by an accountable person or firm, and the mandate names what the agent may do (for example draft and check, but not submit). An agent never makes an attestation on a person's behalf |

**In both paths**, preparing, submitting, signing and later actions remain distinct. Authority for one does not imply authority for another.

### FC-03. Reusable tenure evidence

| Item | Description |
|---|---|
| Fact | Mineral or coal titles covering the work area, their holders and status on a date |
| Authoritative source | Mineral Titles Branch (Mineral Titles Online) |
| Today | Applicant supplies tenure information and a tenure map (Existing [S06]) |
| Proposal | The program checks title status and boundaries directly at submission and at decision |
| Must be true | Title status is checked on the date of reliance; owner permission, where the permittee is not the holder, is handled as a separate fact (Q04) |

### FC-04. Permit status credential

| Item | Description |
|---|---|
| Fact | Permittee, permit number, mine site, term, current amendment and status |
| Authoritative source | The program (MineSpace record) |
| Today | Permits are recorded in MineSpace (Existing [S05]). A 2024 government demonstration showed permit evidence in a market setting [S27], and public code includes credential publishing for permit amendments [S28]. Neither establishes deployment, eligibility for exploration permits, or reliance by any party |
| Proposal | A credential with a current-status check, usable by a water decision-maker (REL-05), a contractor, a lender or an investor |
| Must be true | A relying party can tell whether the credential reflects the current amendment. A permit is not evidence of compliance with its conditions |
| Most promising first use | REL-05: the water exemption depends on holding a Mines Act s. 10 permit. A verifiable permit status could let a water officer confirm that fact without asking the applicant |

### FC-05. Professional standing

| Item | Description |
|---|---|
| Fact | The person who designed an engineered crossing (NOW-I12) holds the required professional standing |
| Authoritative source | The relevant professional regulator, not the Province |
| Proposal | A standing check at the time of submission |
| Must be true | Standing is not treated as evidence that the design is adequate. The regulator decides whether and how to participate |

### FC-06. Engagement records under Nation governance

| Item | Description |
|---|---|
| Fact | Engagement has occurred; for Tier 1, a Nation's documented support or non-objection (Existing tier criterion [S07]) |
| Authoritative source | The Nation, for its own position; the proponent, for its own records |
| Proposal | Only if a Nation chooses: a Nation-issued, scoped statement that the program can verify, limited to this application |
| Must be true | The Nation decides whether to issue, what it says, who may see it and when it expires. It never substitutes for Crown consultation. Absence of a credential means nothing |
| Risk | Creating a digital artifact could pressure Nations or be mistaken for consent. Research with Nations would be required before any design |

### FC-07. Agent-mediated interaction

| Item | Description |
|---|---|
| Proposal | An assistant acting for an applicant reads the profile, prepares a draft package, identifies missing evidence and explains the likely tier, then hands to a person to submit through an existing channel |
| Later stage | Declared program endpoints let an authorized agent check status, receive information requests and respond, under FC-02 |
| Must be true | The assistant discloses that it is an assistant, never states that a permit will be issued or by when, and directs the person to the program or a professional when the profile is silent or uncertain |
| Boundary | The predecessor sample profile suggested a constrained "program guardian" on the program side that assists people and authenticated agents without exposing underlying systems. That remains a hypothesis. This prototype tests only the read-only step: can an independent assistant use a published profile well? |

## 3. Governed publication with did:webvh

This section describes options. **Nothing is implemented, and no cryptography is used yet.**

### 3.1 Three questions that must stay separate

| Question | What answers it | What it does not answer |
|---|---|---|
| **Who published this?** (publisher identity) | A DID controlled by the publisher, resolvable to keys and, potentially, to statements about the publisher | Whether the publisher has authority over the subject matter |
| **Has the content changed since it was published?** (content integrity) | A signature or hash over the exact content, made with the publisher's key | Whether the content is accurate or current |
| **Is the publisher entitled to describe this program?** (authority) | A statement from an authority recognized for that purpose, such as a government attestation that a ministry's DID speaks for a named program | Whether any particular profile version is correct |

A Jordan Forge DID could prove that Jordan Forge published this prototype. It could never establish authority over a provincial program. That gap is the point of the prototype's unofficial label.

### 3.2 What did:webvh offers

From the specification [S23] (v1.0 current; v2.0-alpha draft):

- A **verifiable DID log** (`did.jsonl`): each DID document version is chained by hash to the previous one and signed by an authorized update key, with optional pre-rotation, witnesses and watchers. **Existing (specification).**
- **Path services.** In v1.0 resolvers add `#files` and `#whois` services implicitly. In the v2.0 draft, the controller must declare them. A `/whois` path can return a verifiable presentation about the DID's controller. **Existing (specification); behaviour is version-dependent.**

### 3.3 The key limitation

The DID log proves the history of the **DID document**: keys, services and parameters. It does **not** by itself prove the history of files served from the same web location. A profile served through a `#files` path could change without any new DID log entry. Content history needs its own mechanism. (This is our reading of the specification; confirm with implementers, Q12.)

### 3.4 Options for verifiable content history

| Option | How it works | Strengths | Weaknesses |
|---|---|---|---|
| A. Hash in the DID document | Each profile version's hash is added to a service entry, creating a new DID log entry | Content history inherits the DID log's guarantees | Couples content cadence to key management; DID log grows with every edit |
| B. Signed release manifest | Each release publishes a manifest listing file paths and hashes, signed (for example as a verifiable credential or data integrity proof) with a key in the DID document | Decouples content from DID changes; works with static hosting | Needs a history of manifests (each pointing to its predecessor) and a way to detect a withheld release |
| C. Signed Git history | Commits or tags signed with a key linked to the DID | Reuses existing review and history tools | Ties trust to Git tooling; signature keys must be linked to the DID |
| D. Witnessed manifest log | Option B plus independent witnesses or watchers that record each manifest | Detects rollback and silent changes | More moving parts and governance |

**Working recommendation for a later experiment (Proposed):** Option B, with each manifest referencing the previous one, and the manifest location declared as a service in the DID document. Revisit witnesses (Option D) when more than one publisher participates.

### 3.5 Discovery

A program's DID could declare a service pointing to its current profile and manifest, and its `/whois` presentation could carry an authority attestation from a recognized issuer. An assistant would then: resolve the DID, check the authority attestation, fetch the manifest, verify the profile's hash, and only then use the content. **Proposed.** Which body would issue authority attestations for programs is an open governance question (Q13).

## 4. What would show value

- A water decision-maker confirms Mines Act permit status (FC-04) without asking the applicant, and the applicant notices.
- An application is accepted as complete on first submission more often when prepared with the profile.
- A program steward can publish and update a profile in days, not months, with minimal tooling.
- An independent assistant can verify which version of a profile it relied on.

No volumes, time savings or returns are assumed.

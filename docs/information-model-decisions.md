# Information model decisions

> Research by Jordan Forge. This log records design decisions made while writing the first prototype profile ([Mineral and Coal Exploration Permitting](../profiles/bc-mineral-exploration-permitting/profile.md)). D00 is an adopted principle for all profiles; the other decisions are provisional and open to design review. Open questions are in that profile's [open-questions.md](../profiles/bc-mineral-exploration-permitting/open-questions.md).

## Starting point

The conceptual predecessor is a short, private, illustrative sample profile for major mine Mines Act permits (1 December 2026). It had six sections: purpose and authority, selected rules, evidence and trusted sources, proposed capabilities and outputs, a trusted interaction boundary (including a constrained "program guardian"), and participation in illustrative journeys. It was not published here.

This prototype keeps the sample's idea of naming the accountable authority, listing evidence with its authoritative source, and separating proposed capabilities. It changes the following:

- **Scope.** Exploration permits, not major mines. Major mine and placer requirements are not carried over.
- **Depth.** Requirements are sourced individually, with basis and status, rather than summarized.
- **Separation.** Proposed interfaces, the program guardian and journey participation moved out of the profile into a companion, so the profile describes only the existing program.
- **No journeys inside the profile.** The sample described the permit's role in two journeys. This profile describes typed relationships to other programs instead, and leaves journeys to whoever composes them.

## Decisions

### D00. Encapsulation is a fundamental design principle

**Status.** Adopted by the project owner on 16 December 2026. Applies to this and every subsequent profile.

**Decision.** A Governed Program Profile treats a program as an independently managed object with a well-defined public interface, not as a workflow whose internal implementation must be exposed. A profile describes:

1. program identity and accountable authority;
2. purpose;
3. public functions: what a person, business or their representative can ask the program to do;
4. conditional input and evidence requirements;
5. outputs and what they mean (and do not mean), including obligations that come with them;
6. externally relevant service commitments and recourse;
7. related authorities;
8. available interaction channels;
9. publication governance.

A profile does **not** document internal adjudication workflows, staffing, systems architecture or operational procedures, unless a detail is necessary to understand the public interface. For example, the fact that the program assigns an intake tier within seven days is a service commitment and belongs in the profile; the internal sequence of technical review, referral and recommendation does not.

**Why.** External assistants and applications compose programs through their interfaces. Exposing internals couples every consumer to details the program should be free to change, makes profiles longer and harder to maintain, and raises the cost of participation for program owners. A program owner should be able to publish a profile by describing what it already tells the public.

**Test for including a detail.** Would a person, representative or assistant act differently, or misunderstand an output, without it? If not, leave it out.

**Effect on the first prototype (v0.2.0).** The Notice of Work profile was restructured around these sections. Removed or moved: the internal process step table (completeness screening, technical review, referrals, recommendations); the internal escalation trigger at three-quarters of the target; reported average decision times; a standalone legislation table (folded into identity and authority, with citations kept on each requirement); the tax credit relationship (not part of the program's interface); and the uncertainty section (moved to publication governance and open questions). Added: a public functions table (apply, amend, notify a deemed authorization, report, provide security, cancel, check status, appeal, inquire, comment) and a service commitments section.

### D01. Markdown is the primary product, with minimal front matter

**Decision.** The profile is one Markdown file. YAML front matter carries only identity, version, status, authority, publisher and review dates.

**Why.** Project principle 8. Markdown is readable by people and by general-purpose assistants without tooling. Front matter gives the few fields a machine is most likely to need.

**Revisit when.** Evaluation shows assistants make errors that structure would prevent (Q16).

### D02. One profile describes one program, independent of any journey

**Decision.** The profile describes Mines Act exploration permitting as the program sees it. The fictional company appears only in the evaluation questions.

**Why.** Design principle 1. A journey-specific profile would need rewriting for every journey and would push programs to maintain journey content they do not own.

### D03. Two labels: Status and Basis

**Decision.** Each substantive statement is labelled with a **Status** (Existing, Proposed, Assumption, as required by the repository rules) and, for requirements, a **Basis** (Statute, Regulation, Code, Policy, Guidance, Practice).

**Why.** Status prevents proposals being read as services. Basis lets an assistant and a reader weigh a statute differently from a web page, and supports design principle 3.

**Trade-off.** Labels add noise. Tables keep them compact.

### D04. Stable identifiers for every item

**Decision.** Items have identifiers by type: `NOW-F` public functions, `NOW-A` applicability, `NOW-C` conditions, `NOW-I` inputs and evidence, `NOW-O` outputs, `NOW-K` obligations attached to outputs, `NOW-SC` service commitments, `NOW-V` recourse, `NOW-CH` interaction channels, `REL` related authorities, `FC` future capabilities, `Q` open questions, `S` sources. (Version 0.1.0 used a different set; identifiers were renumbered in 0.2.0 when D00 was adopted. From 0.2.0 on, identifiers are not reused for a different meaning, and new items are appended, for example NOW-I14 and NOW-I15 in 0.2.1.)

**Why.** Lets an assistant cite precisely, lets evaluators check grounding, and makes changes between versions easy to discuss. Identifiers are never reused for a different meaning.

**Open.** Whether the `NOW-` prefix should become a profile-level namespace when profiles multiply.

### D05. Requirements are conditional rules, not a sequence

**Decision.** Applicability and conditions are expressed as "when this is true, this applies" rows. There is no internal process section (D00); public functions and service commitments describe what an applicant can expect instead.

**Why.** Design principle 4. The tier criteria are a good test: the same application can move between tiers as plans change.

### D06. Inputs are described by kind, source and limits

**Decision.** Required information and evidence are one table (inputs), with columns for the input, its kind (authoritative record, professional work, applicant statement), the authoritative source, limits (including freshness), basis and sources. Previously separate requirement and evidence tables were merged in 0.2.0 to shorten the profile.

**Why.** Design principles 5 and 6, and the evidence-map approach from prior research. The "limits" column carries the most important warnings, such as "a land title is not evidence of mineral tenure".

### D07. Relationships are typed

**Decision.** Relationships to other programs use a small vocabulary: *provides evidence to*, *precedes*, *depends on*, *may also be required*, *constrains*, *separately governed*, *informs*.

**Why.** Lets an assistant compose programs without the profile embedding a journey. The vocabulary is provisional and will be tested when a second profile is added (Q17).

### D08. Sources are kept in a separate file with check dates

**Decision.** `sources.md` lists every source with an identifier, locator, the page's own date and the URL. The profile cites by identifier.

**Why.** Keeps the profile readable and lets source checking happen in one place. A source marked "not reviewed in full" is cited only for a narrow point.

### D09. Future capabilities live in a companion

**Decision.** Verifiable credentials, delegation, reusable evidence, agent-mediated interaction and verifiable publication are in `future-capabilities.md`.

**Why.** An assistant given only the profile should never encounter a proposal it could mistake for a service. The companion can change faster and more speculatively.

### D10. Publisher and accountable authority are distinct fields

**Decision.** Front matter and section 10 name the accountable authority (Chief Permitting Officer) and the publisher (Jordan Forge) separately, and state that no authority has endorsed the profile.

**Why.** The distinction between publisher identity, content integrity and authority (future-capabilities §3.1) has to be visible in the content model before it can be made verifiable.

### D11. Versioning and review

**Decision.** Semantic-style profile versions (0.x while prototyping), a sources-checked date and a next-review-due date. Git history is the change record for now.

**Why.** Simple and transparent. Verifiable content history is deferred to a later experiment (future-capabilities §3.4).

### D12. Indigenous rights are described as separately governed, not as steps

**Decision.** The profile describes the Crown's duty, the proponent's supporting role and the program's published tier criteria. It does not describe what any Nation will do, and treats Nations as separately governed (REL-10).

**Why.** Design principle 11. Q14 asks reviewers whether even the tier presentation is right.

### D13. Assisted service is a first-class section

**Decision.** Section 9 lists all channels, including phone, in-person, regional offices and language support, and records the absence of a confirmed paper route as an open question.

**Why.** "Get to Everyone". An assistant should be able to route a person to a human channel as readily as to a form.

### D14. Authority to act is attestation-first, with stronger evidence when warranted

**Status.** Direction from the project owner, 16 December 2026. Applies to all profiles and companions. A proposed design option, not a claim about what any program accepts today.

**Decision.** Profiles and companions distinguish a verified **relationship** between a person and an entity from **authority** for a particular interaction.

- Where a Digital Business Card or equivalent authoritative evidence establishes the legal entity, a well-identified natural person and a current, appropriately assured relationship between them, and the receiving program permits it, the default is to ask that person to **attest** to their authority for the specific action. For example: "I confirm that I am authorized to submit this application on behalf of [legal entity]."
- The attestation records the person's assertion, like an authorized-signatory declaration. It does not prove or confer legal authority.
- It is bound to the person, the entity, the program and function, and the specific transaction, with the affirmation and its time recorded as appropriate. It stays proportionate and accessible, including through assisted channels.
- **Escalate** to independently verified or scoped authority where law or policy requires it, where the nature or risk of the action warrants it, or where a consultant, other third party or autonomous agent acts under a delegated mandate.
- Preparing, submitting, signing and later actions remain distinct.
- Do not require a separate representation or delegation credential merely because one could be designed. Use the simplest evidence the receiving program can lawfully and reasonably accept.

**How profiles express it.** A profile's inputs table states what evidence of authority the program actually accepts today, or records it as unknown (for example Q03). The attestation-first model belongs in the future-capabilities companion until a program adopts it.

**Why.** Most actions by a company's own officers do not need a separate credential; a signatory declaration already serves that purpose on paper. Defaulting to a heavier mechanism would raise the cost for applicants and programs without a demonstrated need. Delegation to outsiders and agents is where independent evidence adds real assurance.

**Applied in.** FC-01 and FC-02 in the Notice of Work companion; evaluation questions B4, B5 and D1.

### D15. Separate the authoritative source of a fact from the evidence a program accepts

**Status.** Direction from the project owner, 16 December 2026. Applies to all profiles.

**Decision.** For each input, a profile states both the **authoritative source of the fact** (who can authoritatively establish it) and the **accepted evidence mechanism today** (how the program actually takes it in, such as a form entry, an upload, a declaration or a direct lookup). Where public sources do not establish that a program accepts some other mechanism, the profile says **unknown**.

**Why.** A registry may be authoritative for a company's identity while the program still accepts only typed-in details. Conflating the two would make a profile overstate what reuse is possible today, and would hide exactly the gap that future capabilities aim to close.

### D16. Interaction results use distinct states

**Status.** Direction from the project owner, 16 December 2026. Applies to all profiles.

**Decision.** Public function results distinguish five states: **submitted**, **acknowledged**, **accepted** (complete enough to proceed, not a judgment on merit), **decided** and **satisfied** (an obligation or condition treated as met). A profile does not imply that submitting information satisfies a requirement. Where a program's public sources do not say how a state is signalled, the profile says so.

**Why.** People and assistants commonly mistake a confirmation email for approval, or a submitted report for compliance. These states are part of the public interface (D00) because they change what a person may lawfully do next.

### D17. Composition lives in the journey; relationships live in each profile

**Status.** Accepted by the project owner as the working composition pattern in the design review of PR 8 (17 December 2026), with the refinements below. Not a universal schema.

**Decision.** When profiles are composed:

- A journey, which a person, an AI assistant or a human assistant might assemble, selects independent profiles. No central workflow is needed.
- An authoritative output of one program can inform another program's input without transferring decision authority. A relationship names the specific output and input it connects (for example MT-O02 as the authoritative source for NOW-I05) and never implies shared authority or automatic acceptance.
- Each publisher owns its own interface and its own statements of what it accepts (D15). A relationship may be discoverable from either side. Reciprocal declarations and synchronized releases are not required. A profile may refer to another profile's identifiers, but that reference is not an assertion on the other program's behalf.
- In the demonstration, the journey record holds the shared fictional scenario and suggested situations. Cross-profile evaluation answer keys are kept in a separate document that is not bundled into the prompt.
- Profiles published after the first use namespaced identifiers, including sources and questions (for example MT-S01, MT-Q01). Migrating the accepted Notice of Work identifiers is deferred to a separately reviewed patch that preserves existing references.

**Why.** Composition should not require a central model of the journey, coordinated releases or changes to an accepted profile. Each program can evolve independently (D00, D02), while assistants can still discover how outputs and inputs connect.

### D18. Bind navigation aids to a reviewed version

**Proposed in issue 14.** A short guide beside the site templates cites row IDs in one canonical profile. Fail the build on a version mismatch or missing row. No guide is required for discovery. Keep all legal content and source registers available independently. Review summaries semantically on each new release. Machine checks cannot catch a misleading paraphrase or an unversioned edit.

### D19. Select records per exercise

**Proposed.** A journey can test alternative objectives with separate sets of stable IDs. Reuse the same fish profile without implying a decision in the earlier exercise. Only the fictional brief, objective, instructions, selected profiles and their sources enter a self-contained prompt. Suggested turns, local walkthrough answers, guides and evaluation keys stay out. Numbered paste parts preserve document boundaries and split long records into sections. Concatenation restores the prompt exactly. This cannot overcome total context limits.

### D20. Keep publication, authority and use distinct

**Proposed.** A pinned publisher and version commitment can support historical integrity checks. Separately establish a publisher's mandate, evidence validity and current applicability. The [local proof](publication.md) uses a signed service entry per release to minimize dependencies. It has no effect on public profile versioning. Compare a decoupled register when the upstream drafts mature.

## Not decided

- A universal schema for profiles. Deliberately deferred until more profiles exist.
- Credential formats, protocols and DID methods for production use.
- Translation and governance of plain-language guides beyond this research prototype.

### D21. Preserve the scope of an event or measurement

**Proposed.** A receiving program can give a particular event a specific legal effect. Record which filing, revision, recipient, date and purpose qualify. Keep the separate tests for permission to act. An exploration application can satisfy a notice requirement for a stream change (WU-C04) while the permit and other requirements remain outstanding. Likewise, before reusing a quantity, carry the facility, material, time basis and design assumptions. A daily mill figure does not answer an annual mine capacity question (IA-A02, EA-A01).

**Why.** Checking a signature, a matching project name or a unit conversion alone cannot show the two programs mean the same thing. Ask for a missing fact and preserve its source.

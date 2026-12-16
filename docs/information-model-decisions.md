# Information model decisions

> Unofficial independent research by Jordan Forge. This log records design decisions made while writing the first prototype profile ([Mineral and Coal Exploration Permitting](../profiles/bc-mineral-exploration-permitting/profile.md)). Each decision is provisional and open to design review. Open questions are in that profile's [open-questions.md](../profiles/bc-mineral-exploration-permitting/open-questions.md).

## Starting point

The conceptual predecessor is a short, private, illustrative sample profile for major mine Mines Act permits (1 December 2026). It had six sections: purpose and authority, selected rules, evidence and trusted sources, proposed capabilities and outputs, a trusted interaction boundary (including a constrained "program guardian"), and participation in illustrative journeys. It was not published here.

This prototype keeps the sample's idea of naming the accountable authority, listing evidence with its authoritative source, and separating proposed capabilities. It changes the following:

- **Scope.** Exploration permits, not major mines. Major mine and placer requirements are not carried over.
- **Depth.** Requirements are sourced individually, with basis and status, rather than summarized.
- **Separation.** Proposed interfaces, the program guardian and journey participation moved out of the profile into a companion, so the profile describes only the existing program.
- **No journeys inside the profile.** The sample described the permit's role in two journeys. This profile describes typed relationships to other programs instead, and leaves journeys to whoever composes them.

## Decisions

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

**Decision.** Items have identifiers by type: `NOW-L` legislation, `NOW-A` applicability, `NOW-C` conditions, `NOW-R` required information, `NOW-E` evidence, `NOW-P` process, `NOW-O` outputs, `NOW-K` continuing obligations, `NOW-V` review, `NOW-S` service channels, `NOW-U` uncertainty, `REL` relationships, `FC` future capabilities, `Q` open questions, `S` sources.

**Why.** Lets an assistant cite precisely, lets evaluators check grounding, and makes changes between versions easy to discuss. Identifiers are never reused for a different meaning.

**Open.** Whether the `NOW-` prefix should become a profile-level namespace when profiles multiply.

### D05. Requirements are conditional rules, not a sequence

**Decision.** Applicability and conditions are expressed as "when this is true, this applies" rows. The process section describes the program's own handling and notes that steps overlap.

**Why.** Design principle 4. The tier criteria are a good test: the same application can move between tiers as plans change.

### D06. Evidence is described by kind, source, purpose and limits

**Decision.** The evidence table has columns for the fact, its purpose in this program, the kind of evidence (authoritative record, professional work, applicant statement), the authoritative source, freshness and limits.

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

**Decision.** Front matter and section 9 name the accountable authority (Chief Permitting Officer) and the publisher (Jordan Forge) separately, and state that no authority has endorsed the profile.

**Why.** The distinction between publisher identity, content integrity and authority (future-capabilities §3.1) has to be visible in the content model before it can be made verifiable.

### D11. Versioning and review

**Decision.** Semantic-style profile versions (0.x while prototyping), a sources-checked date and a next-review-due date. Git history is the change record for now.

**Why.** Simple and transparent. Verifiable content history is deferred to a later experiment (future-capabilities §3.4).

### D12. Indigenous rights are described as separately governed, not as steps

**Decision.** The profile describes the Crown's duty, the proponent's supporting role and the program's published tier criteria. It does not describe what any Nation will do, and treats Nations as separately governed (REL-10).

**Why.** Design principle 11. Q14 asks reviewers whether even the tier presentation is right.

### D13. Assisted service is a first-class section

**Decision.** Section 6 lists all channels, including phone, in-person, regional offices and language support, and records the absence of a confirmed paper route as an open question.

**Why.** "Get to Everyone". An assistant should be able to route a person to a human channel as readily as to a form.

## Not decided

- A universal schema for profiles. Deliberately deferred until more profiles exist.
- Credential formats, protocols and DID methods for production use.
- Whether profiles should be translated or published in plain-language summaries.

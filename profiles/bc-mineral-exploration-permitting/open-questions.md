# Open questions: Mineral and Coal Exploration Permitting profile

> Unofficial independent research. These are questions this prototype could not answer from public sources, or design questions for review. Identifiers are cited from [profile.md](profile.md), [future-capabilities.md](future-capabilities.md) and [evaluation-questions.md](evaluation-questions.md).

## About the program

| ID | Question | Why it matters | How to resolve |
|---|---|---|---|
| Q01 | The 2026 Code Part 9 guidance says the NoW and annual summary requirement moved from s. 9.2.1 to s. 10.1.3, but the annual reporting page still cites s. 9.2.1(3). Which is current? | Precise citation of continuing obligations (NOW-K02) | Read the consolidated Code text; ask the program |
| Q02 | The profile excludes placer, sand and gravel, and quarry permits even though all use a NoW. Is one profile per permit class right, or one NoW profile with class-specific sections? | Profile granularity and maintenance burden | Design review; test with a second profile |
| Q03 | What evidence of authority to act does the program accept today? This is unresolved; the attestation-first model in FC-02 is a proposed option only. More specifically, what evidence does the program accept that an individual or consultant may act for a corporate permittee? Does a Business BCeID suffice, or is a separate authorization needed? What does "representation agreements" in the supporting materials list mean in practice? | Delegation (NOW-I02, FC-02) is a central trust question | Review the online form and NoW Companion; ask FrontCounter BC |
| Q04 | When the permittee is not the registered holder of the mineral claims, what evidence of the holder's permission is required, and must every co-holder agree? | Tenure evidence (NOW-I05, FC-03) | NoW Companion; Mineral Titles Branch |
| Q05 | The water guidance [S19] dates from March 2020. What do Water Sustainability Regulation ss. 34.2–34.5 say now, including any rate or volume limits and engineer powers? | REL-05 is the most promising cross-program reuse case | Read the current regulation |
| Q06 | How does consultation under the Mineral Claims Consultation Framework at claim registration relate to consultation on a later NoW for the same ground? Is anything reused? | Avoiding duplicated burden on Nations and applicants without weakening consultation | Ask the program; review the MCCF six-month review |
| Q07 | Does the *Declaration on the Rights of Indigenous Peoples Act*, as interpreted in *Gitxaala*, change how exploration permit decisions are made? | Profile must not misstate legal obligations (REL-10) | Read the Court of Appeal judgment and any government response; seek legal review |
| Q08 | Is there a paper or fully assisted application route for applicants who cannot use the online portal? | "Get to Everyone" and assisted service (NOW-CH01–CH07) | Ask FrontCounter BC |
| Q09 | Which professional qualifications are required for engineered stream crossing plans and other professional work, and how does the program check standing? | Separates professional standing from report quality (NOW-I12, FC-05) | Code; NoW Companion |
| Q10 | What does the NoW Application Companion (March 2021, 14 MB) add, and is any of it superseded by the 2026 Code changes and tiered intake? | The profile relies on web pages, not the program's own detailed guide | Review the Companion in full |
| Q11 | What do the published mapping requirements specify, and could map and polygon data be reused by other programs such as water or Land Act? | Spatial evidence is a likely reuse candidate | Review the mapping requirements page [S21] |

## About the information model and publication

| ID | Question | Why it matters | How to resolve |
|---|---|---|---|
| Q12 | Is our reading correct that the did:webvh DID log does not attest to the history of files served from the DID's web location? | Determines whether separate content history is needed (future-capabilities §3.3) | Ask did:webvh implementers; test with an implementation |
| Q13 | Who would attest that a publisher's DID has authority to speak for a given program: the ministry, a central registry of programs, or something else? | Separates publisher identity from authority | Governance research; executive discussion |
| Q14 | Should tier criteria that depend on a Nation's position be expressed as a "condition" in the profile at all, or presented differently to avoid implying that Nations are gatekeepers for applicants? | Respect for Indigenous governance; tone of guidance an assistant gives | Review with people experienced in Crown–Indigenous relations |
| Q15 | Is the two-label scheme (Status and Basis) enough, or do reviewers need a third dimension such as confidence or last-verified date per row? | Maintainability versus precision | Design review and AI evaluation results |
| Q16 | How much structured metadata is useful? The prototype uses only YAML front matter and stable identifiers. Would an assistant perform better with machine-readable tables? | Principle 8: add structure only where it shows value | Run the evaluation with and without structure |
| Q17 | Should relationships (REL-*) live in each program's profile, in a separate relationship document, or both? | Composability without embedding a journey | Test when a second profile (Mineral Titles) is added |
| Q18 | Is a Digital Business Card (or equivalent) available for corporate applicants to this program, which roles and entity types does it cover, and at what assurance level? Would the program accept an attestation from a verified related person (FC-02 Path A), and for which actions? | Path A depends on an assured, current person-to-entity relationship and on the program's acceptance | Ask the Digital Business Card service and the program |

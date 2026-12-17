---
profile_id: bc-mineral-titles
title: Mineral Titles (Mineral Tenure Act claims and Free Miner Certificates)
profile_version: 0.1.1
profile_status: unofficial-prototype
jurisdiction: CA-BC
accountable_authority: Chief Gold Commissioner under the Mineral Tenure Act (British Columbia)
publisher: Jordan Forge (independent research; not the accountable authority)
sources_checked: 2026-12-17
next_review_due: 2027-03-17
sources: sources.md
companion: future-capabilities.md
open_questions: open-questions.md
---

# Mineral Titles (Mineral Tenure Act claims and Free Miner Certificates)

> **Unofficial prototype.** This profile is independent research and demonstration material by Jordan Forge. It is not published, reviewed or endorsed by the Government of British Columbia or by any authority it describes. It is not legal advice and must not be relied on to acquire, maintain or transfer mineral title. Always confirm with Mineral Titles and the current law. Source references such as [MT-S03] point to [sources.md](sources.md). Open questions such as MT-Q02 are in [open-questions.md](open-questions.md).

## How to read this profile

This profile describes the program's **public interface**: who it is, what it can do for you, what it needs from you, what it gives back and what that means, which other authorities are involved, how to reach it, and who maintains this description. It does not describe how the program works internally.

It covers the functions a junior mineral exploration company is likely to need: holding a Free Miner Certificate, checking title, applying for new mineral claims, keeping claims in good standing, and transferring them. It does not cover placer claims, coal, mining leases in detail, or legacy and Crown-granted titles except where they limit a cell claim.

All identifiers in this profile begin with `MT-` so that it can be read alongside other profiles, such as the [Notice of Work profile](../bc-mineral-exploration-permitting/profile.md) (identifiers beginning `NOW-`), without confusion.

**Status** labels: **Existing** (cited to a public source), **Proposed** (a future idea; never a real service) or **Assumption** (not yet verified). Unless a row says otherwise, its status is Existing.

**Basis** labels: **Statute** (*Mineral Tenure Act*), **Regulation** (Mineral Tenure Act Regulation), **Policy**, **Guidance** or **Practice** (recommended, not required).

---

## 1. Identity and authority

| Item | Description | Sources |
|---|---|---|
| Program | Mineral Titles: the mineral titles online registry, Free Miner Certificates, and the acquisition, maintenance and transfer of mineral claims and leases | [MT-S01] [MT-S04] [MT-S07] |
| Accountable authority | The **Chief Gold Commissioner**, who must establish and maintain the mineral titles online registry (*Mineral Tenure Act* s. 6.2), supervises gold commissioners and decides disputes and complaints | [MT-S01] ss. 4, 6.2, 13, 40 |
| Administering office | Mineral Titles Branch | [MT-S06] [MT-S10] |
| Responsible ministry | Ministry of Mining and Critical Minerals, as named in the 2025 claims consultation policy. Some Mineral Titles pages still carry the former ministry name (Energy, Mines and Low Carbon Innovation) in their metadata; confirm current | [MT-S06] [MT-S12] |
| Legal basis | *Mineral Tenure Act*, RSBC 1996, c. 292; Mineral Tenure Act Regulation, B.C. Reg. 529/2004 | [MT-S01] [MT-S02] |
| Program policy | Mineral Claims Consultation Framework (MCCF), in effect in Mineral Titles Online since 25 March 2025: new claims are registered only after an application and Crown consultation with First Nations | [MT-S05] [MT-S06] |
| Not covered here | Placer claims and leases, coal, Crown grants, legacy claim conversions, mining lease applications, and the permitting of any work on the ground (see MT-REL01) | [MT-S04] |

## 2. Purpose

Mineral Titles records who holds the provincial government's mineral rights in a given area. The recorded holder of a claim is entitled to the government-owned minerals directly below the claim boundaries; that interest is a chattel (personal property) interest, not land [MT-S01] s. 28. Holding a claim lets the recorded holder use the surface for mining purposes, **subject to the Act and to any permit required under the *Mines Act***: no mining activity may begin until that permit has been issued [MT-S01] s. 14.

**Title is not permission to drill.** The registry establishes tenure. Whether mechanized exploration may proceed is decided separately under the *Mines Act* (see the [Notice of Work profile](../bc-mineral-exploration-permitting/profile.md), NOW-A03).

## 3. Public functions

Results use the same five states as other profiles in this collection: **Submitted**, **Acknowledged**, **Accepted** (complete enough to proceed, not a judgment on merit), **Decided** and **Satisfied** (an obligation treated as met). In this registry, many changes take effect only when **registered** [MT-S01] s. 6.31, so this profile also says when registration happens.

| ID | Function | Who can use it | Main inputs | After submission | Final outcome | Channel | Sources |
|---|---|---|---|---|---|---|---|
| MT-F01 | **Obtain or renew a Free Miner Certificate** (FMC) | Individuals 18 or older who are ordinarily resident in Canada or authorized to work in Canada; Canadian corporations; partnerships of qualifying persons | MT-I01, MT-I02, fee | New FMC: paper form with fee, submitted by mail or in person. Renewal: online in MTO | **Decided**: certificate issued for up to 12 months. It cannot be transferred. Status shows as Active or Expired in MTO client details | MT-CH01, MT-CH02 | [MT-S01] ss. 7–8; [MT-S03] [MT-S08] |
| MT-F02 | **Search title and client records** | Anyone; no login needed | Location, title number or owner | — | Title detail: type, issue date, good-to date, area, owners and registered events (MT-O02) | MT-CH01 | [MT-S09] [MT-S01] s. 6 |
| MT-F03 | **Apply for a new mineral cell claim** | A free miner with a Business BCeID | Cells selected on the MTO map (up to 100 adjoining cells), fee of $1.75/ha | Application **submitted** and paid; an application tenure number and email confirmation are issued. While the application is pending, the selected cells cannot be applied for by anyone else. Before a decision, the Province consults potentially affected First Nations, who have 30 days for an initial response; further consultation follows if concerns are raised. Published target: MT-SC02 | **Decided**: claim registered, registered with accommodations (such as a ministerial order or a mineral reserve, including a No Registration Reserve), or denied with reasons. The applicant may also withdraw. Registration is "no longer automatic" | MT-CH01 | [MT-S05] [MT-S06] [MT-S07] [MT-S11] |
| MT-F04 | **Keep a claim in good standing**: register exploration and development work, or a payment instead of work | Recorded holder or an agent. All recorded holders must hold a valid FMC when it is registered | Statement of work or payment (MT-I04, MT-I05) | **Registered** in MTO; the good-to date is revised on registration. Work reports are then due: 30 days for physical work, 90 days for technical work | Claim continues to its revised good-to date. The obligation is **satisfied** only if the report is approved: the Chief Gold Commissioner may cancel the work recording if a report does not comply, even after a transfer | MT-CH01 | [MT-S01] ss. 29, 33, 33.1; [MT-S04] [MT-S07] [MT-S11] |
| MT-F05 | **Transfer a claim** (bill of sale) | Recorded holder (seller); buyer must be a free miner with a BCeID | Seller registers initiation; buyer registers completion | Initiation **registered**; void if the buyer does not complete within 30 days | Transfer takes effect on completion and fee payment. The good-to date does not change | MT-CH01 | [MT-S01] s. 6.34; [MT-S07] [MT-S11] |
| MT-F06 | **Register a document or notice** against a title (for example a lien or mortgage) | Interested parties | Document; $10 per title | Registered for public record | Public record only; registration does not decide the document's legal effect (Assumption, based on "for public record only") | MT-CH01 | [MT-S07] [MT-S08] |
| MT-F07 | **Reduce or amalgamate claims** | Recorded holder of claims in good standing | Selected cells or claims | Registered | Reduction is in whole cells. Amalgamation creates a new title and cannot be reversed; work must be registered before amalgamating | MT-CH01 | [MT-S11] |
| MT-F08 | **Ask for a dispute or complaint decision** | Recorded holders in a dispute; any interested person for a complaint of false statement or non-mining purpose ($200 fee) | Dispute or complaint | **Submitted** to the Chief Gold Commissioner | **Decided** by the Chief Gold Commissioner, who may make any order considered appropriate. Appeal: see MT-V01 | Chief Gold Commissioner | [MT-S01] ss. 13, 40; [MT-S08] |
| MT-F09 | **Ask a question** | Anyone | — | — | Response | MT-CH02 | [MT-S10] |

## 4. When this program applies

| ID | Rule | Basis | Sources |
|---|---|---|---|
| MT-A01 | To be registered as a recorded holder of a claim, to hold a claim by registering work or payment, or to revise its expiry date, a person (other than the government) must be a free miner | Statute | [MT-S01] s. 7 |
| MT-A02 | A new mineral cell claim is registered only after an application, Crown consultation under the MCCF, and a decision. The MCCF does not apply to existing claims or to leases. The policy does not address maintenance or transfers of existing claims; the registration pages treat them as registrations, not applications | Policy | [MT-S06] [MT-S07] |
| MT-A03 | A claim expires at the end of its good-to date unless work or a payment has been registered on or before that date. It forfeits automatically at midnight; **no notice is sent**. The cell reopens for others at 10:00 a.m. the next day | Statute + Guidance | [MT-S01] s. 35; [MT-S04] [MT-S11] |
| MT-A04 | A claim includes only the mineral rights not already held by others: not those under legacy claims, alienated private land or Crown grants (which may include some minerals), and not parks or reserves | Statute + Guidance | [MT-S01] s. 28; [MT-S11] |
| MT-A05 | The government can pause or restrict new claim registration in defined areas, for example by order in council or mineral reserve. Pauses were in effect in parts of northwestern and north-central BC (extended to 1 January 2027) and over the Qat'muk area (to 31 March 2029) when sources were checked | Statute + Order | [MT-S01] ss. 17, 22; [MT-S12] |
| MT-A06 | Before starting mining activity on land with a surface owner or certain Crown land lessees and disposition holders, the free miner or recorded holder must give notice in the prescribed form and wait the prescribed period, and must compensate the surface owner for loss or damage. Disputes go to the Surface Rights Board | Statute | [MT-S01] s. 19 |
| MT-A07 | A free miner, or an agent of a free miner, may enter mineral lands to explore, except listed places such as dwellings, cultivated land and parks. Entry is not mining activity authorized under the *Mines Act* | Statute | [MT-S01] ss. 11, 14 |

## 5. Inputs and evidence

Each input separates the **authoritative source of the fact** from the **accepted evidence mechanism today** (information model decision D15). Where public sources do not establish that another mechanism is accepted, the table says **unknown**.

| ID | Input | Kind | Authoritative source of the fact | Accepted evidence mechanism today | Limits | Sources |
|---|---|---|---|---|---|---|
| MT-I01 | Access to Mineral Titles Online | — | BCeID | **Business BCeID** for everyone, including individuals (registered as a proprietorship). Individuals are identity-proofed in person. For a company, the branch sets up MTO access for the BCeID user IDs the company names | A login credential. Does not by itself show which people may act for the company (MT-Q03) | [MT-S03] [MT-S08] |
| MT-I02 | Eligibility for a Free Miner Certificate | Applicant statement; for a corporation, the company's statement, which a corporate record could confirm | Individual: the applicant, with proof of authorization to work where relevant. Corporation: BC Registries (existence, incorporation number, name, amalgamation) | Paper form and fee, mailed or delivered. The corporate form asks for the corporate name, incorporation number, address and contacts; a yes/no declaration that the company is registered under the *Business Corporations Act* (or is extraprovincially registered, or is a financial institution, insurer or chartered bank); acknowledgements that an FMC does not authorize mining activity without a regional mines office approval, structures or residential use; and a certification that the information is true and complete, signed by a named person who gives their position in the company. The form lists no attachments. Corporate name changes and amalgamations need BC Registries certificates; other jurisdictions' certificates are not accepted. Whether the branch makes separate documentary or identity checks on a first application: not established (MT-Q04). Acceptance of a registry lookup or credential: **unknown** | An FMC lasts up to 12 months; an amalgamated company needs a new FMC because the old ones become invalid | [MT-S03] [MT-S08] [MT-S15] |
| MT-I03 | Location of a new claim | Applicant statement | Applicant, against the registry map | Cell selection in MTO. Applicants are expected to research which rights are available before applying | No reasons for choosing the area are required; geological research is not requested | [MT-S05] [MT-S11] |
| MT-I04 | Exploration and development work | Applicant statement, followed by a report | Recorded holder; for technical work, the report author | Statement of work registered in MTO within one year of completing the work, then a physical work report (30 days) or technical assessment report (90 days, in the prescribed form). Minimum value per hectare per year: $5 (years 1–2), $10 (3–4), $15 (5–6), $20 after | Registering work is not approval of the report (MT-F04). Mechanized work itself needs a *Mines Act* permit first (MT-REL01) | [MT-S02] ss. 8, 15, 16; [MT-S04] |
| MT-I05 | Payment instead of work | Payment | Recorded holder | Payment registered in MTO; double the work value: $10, $20, $30 or $40 per hectare per year | Covers at least 6 months and at most one year past the current good-to date | [MT-S02] s. 10; [MT-S04] [MT-S08] |
| MT-I06 | Authority of an agent to register for a recorded holder | Document or system permission | The recorded holder | The registration page says the recorded holder "or an agent" may register claim maintenance. How agent authority is established: **unknown** (MT-Q03) | — | [MT-S07] |
| MT-I07 | Co-holder eligibility and participation | Registry record; each holder's own action | The registry, for who the recorded holders are; each recorded holder, for its own participation | Every recorded holder must hold a valid FMC when work or payment is registered. That is an eligibility rule; it does not by itself establish that every co-holder must consent to or join a registration. Which registrations need every co-holder's participation: **unknown** (MT-Q05), except conversions and subdivisions, which the regulation says all recorded holders must apply for | A co-holder who does not contribute to required work may lose its interest after notice | [MT-S01] s. 34; [MT-S02] ss. 3(5), 5.1(3); [MT-S07] |

**Recommended** (Practice): before buying a claim, check its good-to date, title details, complaint and work registrations, and confirm with the seller that work reports were submitted and approved [MT-S11]. The MCCF does not require applicants to engage First Nations; the Province holds the duty to consult [MT-S05].

## 6. Outputs and what they mean

| ID | Output | What it means | What it does not mean | Sources |
|---|---|---|---|---|
| MT-O01 | **Free Miner Certificate** | The holder may acquire, hold and maintain mineral titles, and record work or payment, while it is valid | Not authorization to do mechanized work. Not proof of which individuals may act for a company | [MT-S01] ss. 7–8; [MT-S03] |
| MT-O02 | **Title record** in the registry | The authoritative registry record of the title: number, type, issue date, good-to date, area, recorded holder(s) and registered events. Registry information prevails over other documents | Not a permit. Does not show whether work reports were approved, whether the surface is privately owned, or whether other rights (legacy claims, Crown grants) lie within the area. Valid only on the date checked, because claims forfeit without notice | [MT-S01] ss. 6.4, 28; [MT-S09] [MT-S11] |
| MT-O03 | **Claim registration** after an MCCF application | A new claim exists from its date of issue and runs one year to its first good-to date | Not a decision on any later permit. Consultation at claim stage covered rights granted under the Act and activities that need no *Mines Act* permit, not downstream permitted work | [MT-S05] [MT-S07] |
| MT-O04 | **Accommodation or denial** of a claim application | Registration with conditions or reserves, or a refusal with reasons recorded in MTO. Where a No Registration Reserve is set, the original applicant gets the first opportunity to reapply when it is removed | Not a finding about the applicant. Fee refunds on denial are not described in the sources reviewed (MT-Q06) | [MT-S05] [MT-S06] |
| MT-O05 | **Revised good-to date** | The claim continues to that date | Not approval of the work report (MT-F04) | [MT-S01] s. 33.1; [MT-S11] |
| MT-O06 | **Dispute or complaint decision** | An order of the Chief Gold Commissioner | Subject to appeal (MT-V01) | [MT-S01] ss. 13, 40 |

## 7. Service commitments and recourse

| ID | Commitment or recourse | Basis | Sources |
|---|---|---|---|
| MT-SC01 | Fees: FMC $25 (individuals; $0 for seniors) or $500 (corporations); mineral cell claim $1.75/ha; document registration $10 per title; complaint $200 | Regulation (Schedule B) + Guidance | [MT-S08] |
| MT-SC02 | Claim application target: 90 to 120 days or faster, including a 30-day initial consultation period; extensions may be needed for complex cases. A target, not a guarantee | Policy | [MT-S05] [MT-S06] |
| MT-SC03 | The applicant and affected First Nations are notified of the decision; denials include reasons and are recorded on the application in MTO | Policy | [MT-S05] |
| MT-SC04 | No notice is sent before a claim forfeits | Guidance | [MT-S07] [MT-S11] |
| MT-V01 | Dispute and complaint decisions, and FMC cancellations, may be appealed to a judge of the Supreme Court of British Columbia within 30 days; further appeal to the Court of Appeal needs leave | Statute | [MT-S01] ss. 10, 13, 40 |
| MT-V02 | The Chief Gold Commissioner may extend a time limit, and may set aside a forfeiture caused by a missed deadline. These are discretionary powers, not entitlements | Statute | [MT-S01] ss. 66–67 |

## 8. Related authorities

Each related program is independently governed and makes its own decisions. Relationships are typed, not sequenced.

| ID | Related authority or program | Relationship | Description | Sources |
|---|---|---|---|---|
| MT-REL01 | Mines Act exploration permitting ([Notice of Work profile](../bc-mineral-exploration-permitting/profile.md)) | **Provides evidence to**; **is constrained by** | The title record (MT-O02) is the authoritative source for tenure that the permitting program asks for (NOW-I05) and for identifying the tenure holder whose authorization is needed when the permittee is someone else (NOW-I14). What the permitting program accepts is for that program to state: its profile, as published, describes applicant-listed titles and a tenure map, and says whether it checks the registry directly is **unknown**. This profile does not speak for it. Mineral Titles does not decide permits, and a permit decision does not change title. No mining activity may start on a claim until any required *Mines Act* permit is issued (MTA s. 14(2)). The permitting tier matrix places disturbance outside the acquired tenure in Tier 3 (NOW-C03) | [MT-S01] s. 14; NOW-I05, NOW-I14 and NOW-C03 in the Notice of Work profile |
| MT-REL02 | BC Registries | **Provides evidence to** | Legal existence, name changes and amalgamations of a corporate free miner (MT-I02) | [MT-S03] |
| MT-REL03 | BCeID | **Provides access for** | Business BCeID login to MTO (MT-I01) | [MT-S08] |
| MT-REL04 | First Nations | **Separately governed**; **consulted by the Province** | The Province consults potentially affected First Nations before deciding a new claim application (MT-F03). Nations decide how to respond and what to share. Whether claim-stage consultation is reused for a later permit is not described (MT-Q07). The Chief Gold Commissioner and the Province are appealing to the Supreme Court of Canada from the BC Court of Appeal's decision of 5 December 2025 in *Gitxaala* (2025 BCCA 430), which arose from challenges to the mineral tenure regime. Leave was granted on 21 May 2026 and the hearing is scheduled for 19–20 January 2027. The appeal is pending; this profile does not characterize its legal implications (MT-Q08) | [MT-S05] [MT-S06] [MT-S13] [MT-S14] |
| MT-REL05 | Surface Rights Board | **Decides disputes for** | Disputes about entry onto, and compensation for, privately owned or occupied surface | [MT-S01] s. 19 |
| MT-REL06 | Cabinet and the minister (orders and reserves) | **Constrains** | Orders and mineral reserves can pause or restrict new registrations in an area (MT-A05) | [MT-S01] ss. 17, 22; [MT-S12] |
| MT-REL07 | Land Act and Forest Act authorities | **May also be required** | Sand and gravel are not minerals under the Act and need Land Act tenure. A recorded holder may request forestry permits or licences to cut | [MT-S01] s. 14; [MT-S11] |

## 9. Interaction channels

| ID | Channel | Use | Sources |
|---|---|---|---|
| MT-CH01 | Mineral Titles Online (MTO), https://www.mtonline.gov.bc.ca/ | Public title search without login; claim applications, work and payment registrations, transfers and FMC renewals with a Business BCeID. A replacement system (MTO2) was being introduced when sources were checked | [MT-S07] [MT-S09] [MT-S12] |
| MT-CH02 | Mineral Titles Branch | Mineral.Titles@gov.bc.ca; voice mail 1-866-616-4999; Vancouver office by appointment; paper FMC applications by mail or in person, also through Service BC and FrontCounter BC offices | [MT-S03] [MT-S10] |
| MT-CH03 | Government computer terminals | Cash or cheque payment for claims at a government terminal | [MT-S04] |
| MT-CH04 | Professional help | Agents, consultants and lawyers. Assumption: the program does not describe who may act as an agent (MT-Q03) | [MT-S07] |

A fully assisted route for people who cannot use MTO was not identified beyond office appointments and government terminals (MT-Q09).

## 10. Publication governance

| Item | Value |
|---|---|
| Publisher | Jordan Forge, independent research and demonstration |
| Accountable authority for the program | Chief Gold Commissioner, *Mineral Tenure Act* (not the publisher of this profile) |
| Endorsement | None. No authority has reviewed or approved this profile |
| Profile version | 0.1.1 (revised after design review, 17 December 2026) |
| Changes in 0.1.1 | Removed internal processing detail (monthly batching) and throughput statistics from the public interface; MT-I07 reframed as co-holder eligibility and participation; corporate FMC form interaction added to MT-I02; regulation currency checked on BC Laws; *Gitxaala* appeal described more precisely |
| Sources checked | 17 December 2026 (some pages read from copies cached between November and December 2026; see sources) |
| Next review due | 17 March 2027, after the Supreme Court of Canada hearing in *Gitxaala* (January 2027), or sooner if a source changes (Proposed) |
| Change history | Git history of this repository |
| Corrections | Open an issue in this repository |
| Known source changes | MCCF in effect since 25 March 2025. Mineral Tenure Act verified on the King's Printer free-access mirror, current to 15 December 2026. The BC Laws consolidation of the Mineral Tenure Act Regulation is labelled current to 9 March 2021 but already includes B.C. Reg. 73/2021 (deposited 11 March 2021); no later amendment to it appears in the 2026 cumulative regulations bulletin (to 8 December 2026). See [MT-S02] and MT-Q01 |
| Verifiable publication | Not implemented. See [future-capabilities.md](future-capabilities.md) (Proposed) |

In a real deployment the accountable program would maintain its own profile. This prototype tests whether independently written profiles can be composed around one business objective without merging their authority.

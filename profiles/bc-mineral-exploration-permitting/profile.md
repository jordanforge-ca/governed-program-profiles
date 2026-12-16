---
profile_id: bc-mineral-exploration-permitting
title: Mineral and Coal Exploration Permitting (Mines Act Notice of Work)
profile_version: 0.2.0
profile_status: unofficial-prototype
jurisdiction: CA-BC
accountable_authority: Chief Permitting Officer under the Mines Act (British Columbia)
publisher: Jordan Forge (independent research; not the accountable authority)
sources_checked: 2026-12-16
next_review_due: 2027-03-16
sources: sources.md
companion: future-capabilities.md
open_questions: open-questions.md
---

# Mineral and Coal Exploration Permitting (Mines Act Notice of Work)

> **Unofficial prototype.** This profile is independent research and demonstration material by Jordan Forge. It is not published, reviewed or endorsed by the Government of British Columbia or by any authority it describes. It is not legal advice and must not be relied on to plan or carry out work. Always confirm requirements with the program and the current law. Source references such as [S05] point to [sources.md](sources.md). Open questions such as Q03 are in [open-questions.md](open-questions.md).

## How to read this profile

This profile describes the program's **public interface**: who it is, what it can do for you, what it needs from you, what it gives back and what that means, which other authorities are involved, how to reach it, and who maintains this description. It does not describe how the program works internally.

Requirements are conditional ("when this is true, this applies"), not an ordered checklist. Items have stable identifiers (for example `NOW-C03`) so that people and AI assistants can cite them precisely.

**Status** labels say whether something is real today: **Existing** (cited to a public source), **Proposed** (a future idea; never a real service) or **Assumption** (not yet verified). Unless a row says otherwise, its status is Existing.

**Basis** labels say what kind of instrument a requirement comes from: **Statute**, **Regulation**, **Code** (Health, Safety and Reclamation Code for Mines in British Columbia), **Policy**, **Guidance** or **Practice** (recommended, not required).

---

## 1. Identity and authority

| Item | Description | Sources |
|---|---|---|
| Program | Mines Act permitting for mineral and coal exploration, applied for by Notice of Work (NoW) | [S05] [S06] |
| Accountable authority | The **Chief Permitting Officer**, designated by the minister (Mines Act s. 8.2). Powers may be delegated in writing to inspectors (s. 8.3), who decide most exploration permits | [S01] [S05] |
| Responsible ministry | Ministry of Mining and Critical Minerals (page last updated 28 Aug 2025; confirm current) | [S20] |
| Legal basis | *Mines Act* ss. 1, 10 and 33; Permit Regulation (B.C. Reg. 99/2013); Code Parts 9 and 10 | [S01] [S02] [S04] |
| Program policy | Tiered intake with decision-time targets (since 1 April 2026); multi-year area-based permitting policy (2014) | [S07] [S05] |
| Not covered here | Placer, sand and gravel, quarry and major mine permits. They share the NoW channel but have different requirements and fees | [S06] |

## 2. Purpose

Mechanized exploration "in, on or about a mine" may proceed only under a permit that sets out the authorized work, a conservation and reclamation program, conditions and, where required, security. The Act defines a mine to include any place where the ground is mechanically disturbed to explore for minerals or coal, including exploratory drilling and site reclamation. [S01] ss. 1, 10

## 3. Public functions

What a person or business can ask this program to do.

| ID | Function | Who can use it | Main inputs | Result | Channel | Sources |
|---|---|---|---|---|---|---|
| NOW-F01 | **Apply for an exploration permit** (site-specific or multi-year area-based) | Prospective permittee or its agent | Section 5 | Permit decision (NOW-O01, NOW-O05) | NOW-CH01 | [S05] [S06] |
| NOW-F02 | **Amend a permit** for new work, a changed area or other changes beyond the permit | Permittee or agent | Changed work, maps, reclamation update | Amended permit | NOW-CH01, with or without BCeID | [S05] [S06] |
| NOW-F03 | **Notify a deemed authorization**: induced polarization survey, or one term extension of up to two years | Existing exploration permittee | Permit and mine numbers, dates, polygon, survey or extension details; at least 30 days' notice | Activity becomes part of the permit unless an inspector orders otherwise. Notices go to potentially affected First Nations | NOW-CH01, no fee | [S02] [S14] |
| NOW-F04 | **Submit annual reports**: annual summary of exploration activities; work program update for multi-year area-based permits | Permittee | Previous year's work and reclamation; next year's plan (MYAB) | Reporting obligation met; MYAB work authorized by staff | NOW-CH03 | [S15] [S05] |
| NOW-F05 | **Provide reclamation security** | Permittee | Security in an accepted form (NOW-O02) | Permit condition satisfied | Reclamation security contact | [S11] |
| NOW-F06 | **Cancel or withdraw** an application or permit | Applicant or permittee | Application or permit reference | Cancellation; security returned for rejected or withdrawn applications | NOW-CH01 | [S06] [S11] |
| NOW-F07 | **Check status** | Applicant | Application reference | Current status | NOW-CH03; FrontCounter BC status check | [S06] |
| NOW-F08 | **Appeal** an inspector's decision | Any person adversely affected | Appeal within 30 days | Chief Inspector's decision | Chief Inspector | [S01] s. 33 |
| NOW-F09 | **Ask a question or raise a concern** about a mine or mining activity | Anyone | — | Response | NOW-CH05 | [S16] |
| NOW-F10 | **Comment on an application** when public notice is required (NOW-C06) | Anyone in BC affected or interested | Comment | Considered before a decision | Regional mines public engagement portal | [S13] |

## 4. When this program applies

### 4.1 When a permit is required

| ID | Rule | Basis | Sources |
|---|---|---|---|
| NOW-A01 | Mechanized exploration needs a permit **before** work starts: drilling, excavation and test pits, trenching, site reclamation, and building access by road, water or air | Statute + Guidance | [S01] s. 10(1); [S05] |
| NOW-A02 | Permits are **site-specific** (one to five years; exact locations and disturbance identified up front) or **multi-year area-based** (detailed plan for year one, then a described work area with an annual work program update) | Guidance + Policy | [S05] [S06] |
| NOW-A03 | Holding a mineral claim does not by itself authorize mechanized work | Statute | [S01] s. 10(1) |

### 4.2 Work that may not need a permit

Confirm with the regional office before relying on any of these.

| ID | Activity and limits | Basis | Sources |
|---|---|---|---|
| NOW-A04 | Airborne geophysics; baseline data collection; ground geophysics without exposed electrodes; grid lines with no tree felling (felling may need a *Forest Act* free use permit); hand-tool geological and geochemical sampling | Guidance | [S05] |
| NOW-A05 | Hand-tool pits and trenches with no explosives or expanding grout, each no more than 3 m³ and 1.2 m deep, no more than five unreclaimed at once, and not in a stream or riparian setback | Guidance (Information Update 38) | [S05] [S24] |

### 4.3 Conditions that change what applies

| ID | When | Then | Basis | Sources |
|---|---|---|---|---|
| NOW-C01 | Up to 25 drill sites of 15 m × 15 m; under 1 km new access; no new engineered stream crossings; up to 5 km existing access modification; seasonal camps; water supply for camps and equipment; **and** documented support or non-objection from the most affected First Nation(s) | Tier 1: 40-day decision target | Policy | [S07] |
| NOW-C02 | Any of: trenching or test pits; temporary airstrips, boat ramps or staging areas; camp buildings; bridges, culverts or engineered crossings; up to 5 km new access; up to 10 km existing access modification; up to 20,000 L fuel; up to 25 unreclaimed drill sites at once; **or** the most affected First Nation(s) informed of the work and the application | Tier 2: 90-day decision target | Policy | [S07] |
| NOW-C03 | Any of: blasting; underground exploration; bulk sampling up to 10,000 t; over 5 km new access; over 20,000 L fuel; work in a community watershed; crossings or disturbance outside the acquired tenure; known high cultural heritage concern; over 10 ha new disturbance; coordinated multiple authorizations; **or** engagement not started, significant concerns raised by the most affected Nation(s), or complex overlapping territories | Tier 3: 140-day decision target | Policy | [S07] |
| NOW-C04 | Work in a community watershed | Notify the water licence holder at least 48 hours before starting; have a contingency plan | Code ss. 9.4.1–9.4.2 | [S04] |
| NOW-C05 | Work near streams, wetlands or lakes | Riparian setbacks apply (Code s. 9.5.1, Table 9-1). Some work within a setback needs an inspector-approved management plan | Code | [S04] |
| NOW-C06 | An inspector requires public notice | Publish a notice of filing in the BC Gazette and a local newspaper within 21 days; make the application available at a public location for 30 days; possibly post a site sign | Code ss. 10.3.1–10.3.2 + Guidance | [S13] |
| NOW-C07 | Timber must be cut | Up to 50 m³ on a mineral or coal title: free use permit generated through the NoW (NOW-O03). Over 50 m³: separate Occupant Licence to Cut (REL-04) | Guidance | [S10] |
| NOW-C08 | Water will be diverted for drilling or camp use | Use may be exempt from a water licence only if the Water Sustainability Regulation conditions are met, including holding this permit (REL-05) | Regulation + Guidance | [S19] |

The program assigns the tier at acceptance; the applicant does not choose it. The highest applicable tier applies. [S07]

## 5. Inputs and evidence

What the program needs from an applicant for NOW-F01, where each fact can authoritatively come from, and its limits. **Kind** distinguishes an authoritative record held by an accountable body, professional work by a qualified person, and the applicant's own statement or estimate.

Applications are expected to be "detailed and complete at the time of submission" [S07]. Incomplete applications are not processed [S06].

| ID | Input | Kind | Authoritative source | Limits | Basis | Sources |
|---|---|---|---|---|---|---|
| NOW-I01 | BCeID for online access (Basic for an individual, Business for a legal entity) | Authoritative record | BCeID | A login credential. Does not by itself show authority to bind a company (Q03) | Guidance | [S06] |
| NOW-I02 | Permittee and applicant details, including any agent or representative arrangement | Applicant statement | Permittee; BC Registries for legal identity (Assumption) | Accepted form of agent authorization not confirmed (Q03) | Guidance | [S06] [S18] |
| NOW-I03 | Existing permit or mine numbers and any outstanding annual reports | Authoritative record | MineSpace | Effect of outstanding reports on a decision not stated | Guidance | [S06] |
| NOW-I04 | Permit type and term (one to five years) | Applicant statement | Applicant | — | Guidance | [S06] |
| NOW-I05 | Location, directions and tenure information | Authoritative record (tenure) | Mineral Titles Online (REL-01) | Check title status on the date of reliance. The holder may differ from the permittee (Q04). A land title is not evidence of mineral tenure | Code s. 10.1.3 + Guidance | [S04] [S06] |
| NOW-I06 | Plain-language work program: activities, equipment, land status | Applicant statement | Applicant | Proposed scope is not authorized scope until a permit is issued | Statute (plan of work) | [S01] [S06] |
| NOW-I07 | Water source and estimated use | Applicant estimate | Applicant | Estimates, not measured use | Guidance | [S06] |
| NOW-I08 | At least three metric maps (location, tenure, proposed permit area) and a permitted mine area polygon (shapefile, KML/KMZ or Geomark URL) | Applicant statement | Applicant | Mapping requirements not reviewed in full (Q11) | Code + Guidance | [S04] [S06] [S21] |
| NOW-I09 | Reclamation plan and cost estimate (bond calculator) | Applicant estimate | Applicant; the program sets the security amount | Amount may change with progressive reclamation or new disturbance | Statute + Guidance | [S01] [S06] [S11] |
| NOW-I10 | Records of engagement with Indigenous nations (logs, summaries, descriptions of rights and interests); for Tier 1, documented support or non-objection | Applicant records; the Nation's own statement | Applicant; the Nation for its own position | The Nation decides how its position and knowledge are shared. Records support but do not replace Crown consultation | Guidance + Policy | [S06] [S07] [S12] |
| NOW-I11 | Cultural heritage protection plan with an archaeological chance find procedure | Applicant statement | Applicant | — | Guidance | [S06] [S08] |
| NOW-I12 | Engineered plan for stream crossings that require one | Professional work | Qualified professional | Standing is separate from design quality (Q09). How standing is checked: Assumption | Policy | [S07] |
| NOW-I13 | Actions to minimize adverse impacts, and anything else an inspector requests | Applicant statement | Applicant | — | Code s. 10.1.3 | [S04] |

**Recommended before applying** (Practice): begin engagement with Indigenous nations before plans are final; contact overlapping tenure holders such as forest licensees, guide outfitters, trappers and water licensees; check other authorizations (section 8); use pre-submission guidance from regional staff (NOW-CH04). [S08] [S09] [S07]

The program's detailed guide, the NoW Application Companion (March 2021), was not reviewed for this version (Q10). [S22]

## 6. Outputs and what they mean

| ID | Output | What it means | What it does not mean | Sources |
|---|---|---|---|---|
| NOW-O01 | **Mines Act permit** (exploration) | The holder may carry out the authorized work in the authorized area and term, subject to its conditions and the Code | Not evidence that conditions are being met. Does not authorize work governed by other authorities (section 8) | [S01] [S05] |
| NOW-O02 | **Reclamation security requirement** | The amount and form of security the permittee must provide. Accepted forms: GICs (under $25,000), cash equivalents, irrevocable standby letters of credit, reclamation surety bonds on the prescribed form | Not a fee. Held until reclamation obligations are met; only the Chief Inspector can authorize release | [S11] |
| NOW-O03 | **Free use permit** for up to 50 m³ of timber on a mineral or coal title | Generated through the NoW | Does not cover more than 50 m³ | [S10] |
| NOW-O04 | **Permit record** in MineSpace | The current permit, status and amendments | Status alone is not the permit's terms | [S05] |
| NOW-O05 | **Refusal** | No permit issued | Reasons and options to reapply are not described in the sources reviewed | [S01] s. 10(3) |

### 6.1 Obligations that come with a permit

| ID | Obligation | Basis | Sources |
|---|---|---|---|
| NOW-K01 | Keep permits and authorizations at the mine during exploration | Code | [S04] |
| NOW-K02 | Submit an annual summary of exploration activities, including reclamation, by 31 March for the previous year (NOW-F04) | Code s. 10.1.3 (see Q01) | [S04] [S15] |
| NOW-K03 | Multi-year area-based permittees submit a work program update for the coming year (NOW-F04) | Permit condition + Policy | [S05] [S15] |
| NOW-K04 | Comply with permit conditions and Code Part 9, including riparian setbacks, soil salvage, fuel stored at least 30 m from watercourses, drill holes sealed within one year of cessation, camp reclamation and waste removal | Code + Permit | [S04] |
| NOW-K05 | Amend the permit before changing work beyond it (NOW-F02) | Guidance | [S05] |

## 7. Service commitments and recourse

| ID | Commitment or recourse | Basis | Sources |
|---|---|---|---|
| NOW-SC01 | No application fee for exploration | Guidance | [S06] |
| NOW-SC02 | Acceptance and tier confirmed within 7 calendar days of submission | Policy | [S07] |
| NOW-SC03 | Decision-time targets of 40, 90 or 140 days by tier, counted from acceptance and excluding time waiting for the applicant. These are targets, not guarantees | Policy | [S07] |
| NOW-SC04 | If a target passes without a decision, the Chief Permitting Officer has 14 days to decide or meet the applicant | Policy | [S07] |
| NOW-SC05 | Before a decision, affected First Nations are consulted and, where relevant, other agencies, tenure holders and the public are notified. The Crown's duty to consult belongs to the Province, not the applicant | Constitutional duty + Guidance | [S05] [S12] |
| NOW-V01 | Appeal to the Chief Inspector within 30 days (NOW-F08). An appeal does not stay the decision unless ordered | Statute | [S01] s. 33 |

## 8. Related authorities

Each related program is independently governed and makes its own decisions. Relationships are typed so they are not read as a sequence.

| ID | Related authority or program | Relationship | Description | Sources |
|---|---|---|---|---|
| REL-01 | Mineral Titles (Mineral Tenure Act) | **Provides evidence to** | Tenure information for NOW-I05. A Free Miner Certificate is needed to hold or record mineral title, not to apply for this permit | [S18] |
| REL-02 | Mineral Claims Consultation Framework | **Precedes, for new claims** | Since March 2025, new claims are registered only after an application with First Nations consultation. Its relationship to consultation on a later NoW is not described (Q06) | [S17] |
| REL-03 | BC Registries | **Provides evidence to** | Legal identity of a corporate permittee (Assumption for NoW use). Corporate Free Miner Certificate applications use a BC Registries certificate | [S18] |
| REL-04 | Forest Act authorizations | **May also be required** | Occupant Licence to Cut over 50 m³; Special Use Permit for access roads | [S10] |
| REL-05 | Water Sustainability Act authorizations | **Depends on this permit** | Exploration water use may be exempt from a licence only where a Mines Act s. 10 permit is held and conditions are met (unrecorded water; no sensitive or reserved streams; no permanent works; screened intake; camp of up to 20). Otherwise a licence or use approval is needed. Guidance dated 2020 (Q05) | [S19] |
| REL-06 | Land Act tenure | **May also be required** | Occupying Crown land beyond what tenure and the permit cover. Trigger not described | [S10] |
| REL-07 | Heritage Conservation Act | **Constrains** | Listed by the program; chance find procedure required (NOW-I11) | [S09] [S08] |
| REL-08 | Other provincial Acts (for example Wildfire, Wildlife, Environmental Management) | **May also be required** | Listed by the program without triggers | [S09] |
| REL-09 | Federal authorities (for example Fisheries Act, Species at Risk Act, Migratory Birds Convention Act, Explosives Act) | **May also be required** | Listed by the program. Decided by federal authorities | [S09] |
| REL-10 | Indigenous nations | **Separately governed** | Nations have their own governance, territories, interests and, in some cases, agreements with the Province. Their positions and knowledge are theirs to share. The effect of the *Declaration on the Rights of Indigenous Peoples Act* and *Gitxaala* on this program is unresolved (Q07) | [S12] [S25] [S26] |

## 9. Interaction channels

| ID | Channel | Use | Sources |
|---|---|---|---|
| NOW-CH01 | FrontCounter BC online | Apply, amend, cancel and notify deemed authorizations; pre-application checklist. Amend and cancel forms also work without a BCeID | [S06] [S14] |
| NOW-CH02 | FrontCounter BC by phone, email and in person | 1-877-855-3222; FrontCounterBC@gov.bc.ca; office locations online | [S06] |
| NOW-CH03 | MineSpace | Status, permit records, annual reports | [S05] [S15] |
| NOW-CH04 | Regional mines offices | Prince George, Smithers, Kamloops, Cranbrook and Victoria; pre-submission guidance | [S16] [S07] |
| NOW-CH05 | General mines inquiries | 1-833-978-9798; mines.inquiries@gov.bc.ca | [S16] |
| NOW-CH06 | Language and accessibility support | Help in over 220 languages and other accessible options through Service BC | [S16] |
| NOW-CH07 | Professional help | Consultants, agents and qualified professionals. Assumption: not stated by the program | — |

A paper or fully assisted application route was not identified (Q08).

## 10. Publication governance

| Item | Value |
|---|---|
| Publisher | Jordan Forge, independent research and demonstration |
| Accountable authority for the program | Chief Permitting Officer, Mines Act (not the publisher of this profile) |
| Endorsement | None. No authority has reviewed or approved this profile |
| Profile version | 0.2.0 (prototype for design review) |
| Sources checked | 16 December 2026 |
| Next review due | 16 March 2027, or sooner if a source changes (Proposed) |
| Change history | Git history of this repository |
| Corrections | Open an issue in this repository |
| Known source changes | Tiered intake began 1 April 2026. Code Part 9 was revised in 2026, moving the NoW and annual summary provision to s. 10.1.3 (Q01). Statutes were read from the King's Printer mirror because bclaws.gov.bc.ca was unreachable |
| Verifiable publication | Not implemented. See [future-capabilities.md](future-capabilities.md) (Proposed) |

In a real deployment the accountable program would maintain its own profile. This prototype tests whether the content and shape are useful before any authority is asked to consider it.

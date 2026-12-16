---
profile_id: bc-mineral-exploration-permitting
title: Mineral and Coal Exploration Permitting (Mines Act Notice of Work)
profile_version: 0.2.1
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

What a person or business can ask this program to do, and what happens next. Results use five distinct states so that sending something is never mistaken for meeting a requirement:

| State | Meaning |
|---|---|
| **Submitted** | The applicant has sent something through a channel |
| **Acknowledged** | The channel or program confirms it was received. Not a judgment on content |
| **Accepted** | The program confirms a submission is complete enough to proceed. Not a judgment on accuracy or merit |
| **Decided** | The accountable authority has made a decision |
| **Satisfied** | The program treats an obligation or condition as met |

| ID | Function | Who can use it | Main inputs | After submission | Final outcome | Channel | Sources |
|---|---|---|---|---|---|---|---|
| NOW-F01 | **Apply for an exploration permit** (site-specific or multi-year area-based) | Prospective permittee, or an agent with a letter of agency (NOW-I02) | Section 5 | The online form checks only that required fields are filled; this "does not constitute a review of the accuracy, consistency, or appropriateness" of the information [S22 p. 74]. Within 7 calendar days the program either **accepts** the application and confirms its tier, or sends it back for further work (not accepted). During review the program may send information requests; the decision clock pauses while it waits for the applicant | **Decided**: permit issued with conditions (NOW-O01) or refused (NOW-O05). A permit may require security before issue (NOW-O02) | NOW-CH01 | [S05] [S06] [S07] [S22] |
| NOW-F02 | **Amend a permit** for new work, a changed area or other changes beyond the permit | Permittee or agent | Changed work, maps, reclamation update | Handled as a new NoW application for the same permit; the same acceptance step applies (Assumption that tiering applies to amendments; Q19) | **Decided**: amended permit or refusal | NOW-CH01, with or without BCeID | [S05] [S06] [S22] |
| NOW-F03 | **Notify a deemed authorization**: induced polarization survey, or one term extension of up to two years | Existing exploration permittee | Permit and mine numbers, dates, polygon, survey or extension details; at least 30 days' notice | Notice **submitted**; sent to potentially affected First Nations. Whether and how the program acknowledges a notice is not stated (Q21) | Activity is deemed authorized and becomes part of the permit unless an inspector orders that the deemed authorization does not apply. No separate decision is issued | NOW-CH01, no fee | [S02] [S14] |
| NOW-F04 | **Submit annual reports**: annual summary of exploration activities; work program update for multi-year area-based permits | Permittee | Previous year's work and reclamation; next year's plan (MYAB) | Report **submitted** through MineSpace. Whether the program confirms that a report meets the requirement is not stated | Summary: reporting obligation (NOW-K02) **satisfied** only if the program accepts the report (how this is signalled is unknown; Q21). MYAB update: next year's work proceeds only once authorized by staff | NOW-CH03 | [S15] [S05] |
| NOW-F05 | **Provide reclamation security** | Permittee or applicant | Security in an accepted form (NOW-O02) | Security **submitted** to the program | Condition **satisfied** when the program accepts the security in the required amount and form. Security is held until reclamation obligations are met; release needs the Chief Inspector's authorization | Reclamation security contact | [S11] [S01] s. 10(4) |
| NOW-F06 | **Cancel or withdraw** an application or permit | Applicant or permittee | Application or permit reference | Request **submitted** | Cancellation or withdrawal. Security is returned for rejected or withdrawn applications. Cancelling a permit does not by itself end reclamation obligations (Assumption; Q20) | NOW-CH01 | [S06] [S11] |
| NOW-F07 | **Check status** | Applicant | Application reference | — | Current status as shown by the program | NOW-CH03; FrontCounter BC status check | [S06] |
| NOW-F08 | **Appeal** an inspector's decision | Any person adversely affected | Appeal within 30 days | Appeal **submitted** to the Chief Inspector. An appeal does not stay the decision unless ordered | **Decided** by the Chief Inspector | Chief Inspector | [S01] s. 33 |
| NOW-F09 | **Ask a question or raise a concern** about a mine or mining activity | Anyone | — | — | Response | NOW-CH05 | [S16] |
| NOW-F10 | **Comment on an application** when public notice is required (NOW-C06) | Anyone in BC affected or interested | Comment | Comment **submitted** through the portal | Considered before a decision. No individual response is promised in the sources reviewed | Regional mines public engagement portal | [S13] |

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

### 4.3 Intake tiers

The program publishes a **Mineral Exploration Permitting Matrix** [S07], effective 1 April 2026. It sets the decision-time target (NOW-SC03). The matrix has three columns for each tier: activity type, activity level and land disturbance, and First Nations engagement. The rows below follow the matrix as published, with its own wording for thresholds.

| ID | Tier | Activity type | Activity level and land disturbance | First Nations engagement |
|---|---|---|---|---|
| NOW-C01 | **Tier 1, Streamlined** (40-day decision) | Surface drilling; new exploration access; existing access modification; helipads; short-term industrial camp; water supply | ≤ 25 small (15 m × 15 m) drill sites; < 1 km new exploration access construction; no new QP-engineered stream crossings; ≤ 5 km existing access modification; seasonal camps including constructed pads; water supply for camps and mining equipment | Documented support or non-objection from First Nation(s) who are proportionally most impacted by the proposed activity |
| NOW-C02 | **Tier 2, Standard** (90-day decision) | Any Tier 1 activities plus any of: temporary air strips, boat ramps or staging areas; camp buildings; mechanical trenching or test pits; bulk fuel or lubricant storage; bridges, culverts and crossings | Up to 25 unreclaimed drill sites at any given time; ≤ 5 km new exploration access construction; new stream crossings requiring QP-engineered plans; camp buildings remaining on site year-round; ≤ 10 km existing access modification; ≤ 20,000 L fuel storage | First Nations have been informed of the details of work being planned, **and** are aware of the permit application being submitted |
| NOW-C03 | **Tier 3, Enhanced** (140-day decision) | Any Tier 1 or 2 activities plus any of: blasting; underground exploration; producing regional mineral mines; explosive magazine storage; seismic testing using explosives; bulk sampling; ore and/or waste stockpiles; coordinated multiple authorizations | > 5 km new exploration access construction; > 20,000 L fuel storage; ≤ 10,000 t bulk sampling of ore; work in a community watershed; stream crossings or other disturbance outside the acquired tenure; in an area of known high cultural heritage concern; total new disturbance > 10 ha | Any of: engagement has not commenced; the most proportionally impacted First Nation(s) have communicated significant concerns about the project; the project area is complex with respect to overlapping First Nation territories |

**Rule stated by the matrix:** "Timelines will be determined based on the highest tier that applies." [S07] The program assigns the tier when it accepts the application (NOW-SC02); the applicant does not choose it.

**Reading the matrix.** The published thresholds are upper or lower bounds for each tier, not ranges, so some bounds overlap (for example, ≤ 5 km of new access in Tier 2 includes the < 1 km of Tier 1). This profile does not resolve the overlaps. The matrix also does not place some situations in any tier, for example more than 25 unreclaimed drill sites at one time or more than 10 km of existing access modification. How the program classifies these is unknown (Q19).

### 4.4 Other conditions

| ID | When | Then | Basis | Sources |
|---|---|---|---|---|
| NOW-C04 | Work in a community watershed | Notify the water licence holder at least 48 hours before starting; have a contingency plan | Code ss. 9.4.1–9.4.2 | [S04] |
| NOW-C05 | Work near streams, wetlands or lakes | Riparian setbacks apply (Code s. 9.5.1, Table 9-1). Some work within a setback needs an inspector-approved management plan | Code | [S04] |
| NOW-C06 | An inspector requires public notice | Publish a notice of filing in the BC Gazette and a local newspaper within 21 days; make the application available at a public location for 30 days; possibly post a site sign | Code ss. 10.3.1–10.3.2 + Guidance | [S13] |
| NOW-C07 | Timber must be cut | Up to 50 m³ of merchantable timber on a mineral or coal title: free use permit generated through the NoW (NOW-O03). Over 50 m³: separate Occupant Licence to Cut, which a mines inspector cannot issue (REL-04). A permit is generally needed to remove any timber from Crown land, merchantable or not | Guidance | [S10] [S22 p. 6] |
| NOW-C08 | Water will be diverted for drilling or camp use | Use may be exempt from a water authorization only if Water Sustainability Regulation ss. 34.3–34.5 are met, including holding this permit and a camp of no more than 20 people (REL-05) | Regulation | [S29] |


## 5. Inputs and evidence

What the program needs from an applicant for NOW-F01. Each input separates two things:

- **Authoritative source of the fact**: who can authoritatively establish it (a registry, the applicant, a professional, a Nation).
- **Accepted evidence mechanism today**: how the program actually takes the fact in now, as far as public sources show. Where acceptance of any other mechanism (for example a registry lookup or a credential) is not established, the table says **unknown**.

**Kind** is an authoritative record held by an accountable body, professional work by a qualified person, or the applicant's own statement or estimate.

Applications are expected to be "detailed and complete at the time of submission" [S07]. Incomplete applications are not processed [S06]. The detailed guide is the NoW Application Companion (March 2021) [S22]; it predates the 2026 tiers and Code changes, so this profile cites it only where current program pages do not say otherwise.

| ID | Input | Kind | Authoritative source of the fact | Accepted evidence mechanism today | Limits | Sources |
|---|---|---|---|---|---|---|
| NOW-I01 | Access to the online application | — | BCeID (Basic for an individual, Business for a legal entity) | Login with BCeID. A Business BCeID links the permit to the company rather than an individual [S22 p. 9] | A login credential. Does not by itself show authority to act for a company (Q03) | [S06] [S22] |
| NOW-I02 | Permittee and applicant identity, and any agent relationship | Applicant statement; for agents, a document from the company | Legal identity: BC Registries. Agent authority: the company | Contact information entered on the form. An agent must upload a **letter of agency or representation agreement** from the company [S22 p. 73]. Acceptance of a registry lookup or credential: **unknown** | Companion dated 2021; confirm current practice. What, if anything, is required of a company's own officer beyond Business BCeID and the declaration (NOW-I15) is not stated (Q03) | [S06] [S22] |
| NOW-I03 | Existing permit or mine numbers and any outstanding annual reports | Authoritative record | MineSpace | Applicant enters numbers. Whether the program checks MineSpace directly: **unknown** | Effect of outstanding reports on a decision not stated | [S06] |
| NOW-I04 | Permit type and term (one to five years) | Applicant statement | Applicant | Form entry | — | [S06] |
| NOW-I05 | Location, directions and tenure covering the work and access | Authoritative record (tenure) | Mineral Titles Online (REL-01) | Applicant lists titles and provides a title (tenure) map numbering every title that overlaps the work area or is used for access [S22 p. 25]. Whether the program checks Mineral Titles Online directly: **unknown** | Check title status on the date of reliance. A land title is not evidence of mineral tenure | [S04] [S06] [S22] |
| NOW-I06 | Plain-language work program: activities, equipment, land status, timber volume | Applicant statement | Applicant | Form entry and uploads; total merchantable timber volume to be cut must be stated [S22 p. 41] | Proposed scope is not authorized scope until a permit is issued | [S01] [S06] [S22] |
| NOW-I07 | Water source and estimated use, and changes in or about a stream | Applicant estimate | Applicant | Form entry | Estimates, not measured use | [S06] [S22] |
| NOW-I08 | Maps and spatial data | Applicant statement | Applicant | At least three computer-generated metric maps in PDF (location, tenure, proposed permit area); hand-drawn maps not accepted [S22 p. 20]. A permitted mine area polygon (shapefile, KML/KMZ or Geomark URL) is required by the current program page [S06] | The 2021 Companion called the polygon optional; the current page requires it. Mapping requirements page not reviewed in full (Q11) | [S04] [S06] [S21] [S22] |
| NOW-I09 | Reclamation plan and cost estimate | Applicant estimate | Applicant; the program sets the security amount | Plan and estimate in the application, using the bond calculator | Amount may change with progressive reclamation or new disturbance | [S01] [S06] [S11] |
| NOW-I10 | Engagement with Indigenous nations; for Tier 1, documented support or non-objection | Applicant records; the Nation's own statement | Applicant, for its records; the Nation, for its own position | An up-to-date engagement record attached to the application [S22 p. 15]. Form of documented support or non-objection the program accepts: **unknown** (Q14) | The Nation decides how its position and knowledge are shared. Records support but do not replace Crown consultation | [S06] [S07] [S12] [S22] |
| NOW-I11 | Cultural heritage protection plan with an archaeological chance find procedure | Applicant statement | Applicant | Upload | — | [S01] s. 10(1); [S06] [S08] |
| NOW-I12 | Engineered plan for stream crossings that require one | Professional work | Qualified professional | Upload. How the program checks the professional's standing: **unknown** (Q09) | Standing is separate from design quality | [S07] |
| NOW-I13 | Actions to minimize adverse impacts, and anything else an inspector requests | Applicant statement | Applicant | Form entry; responses to information requests | — | [S04] |
| NOW-I14 | Tenure owner authorization, where the permittee is not the tenure holder | Document from the tenure holder | Recorded tenure holder | A tenure owner authorization noting that the tenure holder remains responsible for all activities on their tenure [S22 p. 43]. Whether every co-holder must sign: **unknown** (Q04) | Companion dated 2021; confirm current practice | [S22] |
| NOW-I15 | Declarations | Applicant statement | Applicant | Tick boxes: privacy declaration; consent to disclose the referral contact; confirmation that the information is complete and accurate [S22 pp. 73, 75] | Records the applicant's assertion; it is not verification by the program | [S22] |

**Recommended before applying** (Practice): begin engagement with Indigenous nations before plans are final, and share a draft application with them where possible; contact overlapping tenure holders such as forest licensees, guide outfitters, trappers and water licensees; check other authorizations (section 8); use pre-submission guidance from regional staff (NOW-CH04). [S08] [S09] [S07] [S22 p. 14]

## 6. Outputs and what they mean

| ID | Output | What it means | What it does not mean | Sources |
|---|---|---|---|---|
| NOW-O01 | **Mines Act permit** (exploration) | The holder may carry out the authorized work in the authorized area and term, subject to its conditions and the Code | Not evidence that conditions are being met. Does not authorize work governed by other authorities (section 8) | [S01] [S05] |
| NOW-O02 | **Reclamation security requirement** | The amount and form of security the permittee must provide. Current program pages say security may be required as a condition of a permit; the 2021 Companion says all NoW applicants must post it before a permit is issued [S22 p. 31] (Q22). Accepted forms: GICs (under $25,000), cash equivalents, irrevocable standby letters of credit, reclamation surety bonds on the prescribed form | Not a fee. Held until reclamation obligations are met; only the Chief Inspector can authorize release | [S01] s. 10(4); [S11] [S22] |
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
| REL-05 | Water Sustainability Act authorizations | **Depends on this permit** | A Mines Act s. 10 permit holder is exempt from needing a water authorization to divert and use unrecorded water for mineral exploration and for a related camp of no more than 20 people (WSR s. 34.3(1)), subject to restrictions: no recorded water; no sensitive streams, protected-area diversion points, or streams or aquifers under certain orders or treaty or Nisga'a water reservations; no permanent or semi-permanent works in the channel; equipment removed and intakes screened; no significant harm or adverse effect on lawful users (s. 34.4). An engineer may require a full application where significant adverse impacts are possible, which removes the exemption for that stream (s. 34.5). Without a permit, the exemption covers only single-person mechanical hand drills and rock saws (s. 34.3(2)). Otherwise a licence or use approval is needed | [S29] [S19] |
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
| Profile version | 0.2.1 (prototype for acceptance) |
| Sources checked | 16 December 2026 |
| Changes in 0.2.1 | Inputs separate authoritative sources from accepted evidence mechanisms; function results distinguish submission, acknowledgement, acceptance, decision and satisfaction; intake tiers restated from the published matrix; water exemption updated to the current regulation; NoW Companion material added where current pages are silent |
| Next review due | 16 March 2027, or sooner if a source changes (Proposed) |
| Change history | Git history of this repository |
| Corrections | Open an issue in this repository |
| Known source changes | Tiered intake began 1 April 2026. Code Part 9 was revised in 2026, moving the NoW and annual summary provision to s. 10.1.3 (Q01). Mines Act verified on BC Laws (current to 15 December 2026) and Water Sustainability Regulation on the King's Printer free-access mirror (current to 1 December 2026, last amended 11 May 2026) |
| Verifiable publication | Not implemented. See [future-capabilities.md](future-capabilities.md) (Proposed) |

In a real deployment the accountable program would maintain its own profile. This prototype tests whether the content and shape are useful before any authority is asked to consider it.

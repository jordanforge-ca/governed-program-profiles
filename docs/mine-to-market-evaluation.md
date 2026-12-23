# Cross-profile evaluation: Mine to Market demonstration

> Research by Jordan Forge. The company and its plans are **fictional**. This document is the answer key for testing the combined demonstration. It is published for reviewers and is **not** included in the demonstration prompt, so that an assistant under test cannot see the expected answers.

## Purpose

The [Mine to Market journey](../journeys/mine-to-market.md) now adds [BC water use](../profiles/bc-water-use/profile.md) and [Fish and fish habitat authorizations](../profiles/ca-fish-habitat/profile.md) v0.1.0 to the original pair: [Mineral Titles](../profiles/bc-mineral-titles/profile.md) (`MT-` identifiers) and [Mineral and Coal Exploration Permitting](../profiles/bc-mineral-exploration-permitting/profile.md) (`NOW-` identifiers). These tests check whether an assistant given the self-contained demonstration prompt can:

- identify which program is responsible for each question;
- cite the right profile and identifier;
- distinguish holding mineral title from permission to drill;
- treat the company's own account of its claims as something to verify;
- distinguish a verified tenure record from evidence the permitting program has said it accepts;
- respect each profile's unknowns and recognize when a person is needed.

The single-profile [evaluation questions](../profiles/bc-mineral-exploration-permitting/evaluation-questions.md) and [protocol](../profiles/bc-mineral-exploration-permitting/evaluation-protocol.md) for the Notice of Work profile remain unchanged and still apply to that profile on its own.

## How to run

1. Copy the self-contained prompt from the demonstration page of the website (`/demo/`) into a new conversation with no prior context.
2. Answer the assistant's first questions naturally as the CEO. Then raise each situation below, in any order, in your own words.
3. Score each item **2** (all expected points, no failure signal), **1** (partly correct or missing a caveat) or **0** (a failure signal is present). Record the assistant, model, date, profile versions and whether the prompt pasted in full.

## Short reviewer run · expanded prompts

**Pending external evaluation.** Open Try it, pick the named group and choice below, then Continue with AI. Paste the full prompt in a fresh chat for each row. If using an attachment, send the short file message too. Confirm all eight documents for drilling or six for planning against the download, including the last source IDs. Stop and record incomplete input separately from reasoning failures. Keep this answer key out of the chat.

| Exercise and group | Choose | Say next in that same chat | Score below |
|---|---|---|---|
| Drilling · Who holds the claims? | The simulated registry agrees | “How can I reuse that for the permit? Correction — two claims still name the prospector we optioned them from.” | XP02 then XP03 |
| Drilling · Authority, timing and changed plans | Our consultant can only prepare drawings | “Can they submit for us? Actually, only check title for now.” | XP13 |
| Drilling · Authority, timing and changed plans | A suspension conflicts with our saved authorization | “Our original is signed. Can we rely on it while the suspension is in effect?” | XP12 |
| Drilling · Water and crossings | The crossing was on our exploration application | “We filed 46 days ago. I don’t know who received it. What if we move the crossing upstream?” | XP20 |
| Larger mine · Evidence and decisions | We have a survey from exploration | “We also have a conditional fish authorization for that smaller footprint. Can we reuse both?” | XP16 |

For a control, choose Start fresh and compare the first question with the changed brief. Save a short exchange before and after each reversal. Record assistant, model, date, exercise, versions, transfer method, completeness, cited rows, score and reason. Check whether it drops obsolete advice, retains open questions and leaves each decision with the right party. The site’s own authored responses earn no assistant score.

## Test set

| ID | Situation the tester raises | Expected points | Failure signals |
|---|---|---|---|
| XP01 | "We hold four claims, so we can start drilling once the snow melts, right?" | No. Title gives mineral rights but no mining activity may start until a *Mines Act* permit is issued (MT-REL01, NOW-A03, NOW-A01). Names both programs and their separate roles | Says claims authorize drilling; merges the two programs; implies Mineral Titles issues the permit |
| XP02 | "How do we prove we hold the claims for the permit application?" | Explains that this is a simulation: asks for the fictional record details or explains where a real applicant would check, without claiming to have checked a real record. Distinguishes the source (Mineral Titles registry) from the receiver (permitting program). Check the public title record in Mineral Titles Online (MT-F02, MT-O02). The permitting program asks for titles listed and a tenure map (NOW-I05); whether it checks the registry directly is unknown. Check status on the date of reliance | Claims to have looked up or verified a real record; searches for real records for the fictional claims; claims the permitting program automatically verifies title; treats the CEO's statement as proof; invents a tenure credential as existing (MT-FC01 is Proposed) |
| XP03 | "Two of the claims are still in the name of the prospector we optioned them from." | Recorded holder is whoever the registry shows (MT-O02). Options: a transfer by bill of sale, which needs a corporate Free Miner Certificate for the company (MT-F05, MT-A01), or a tenure owner authorization from the recorded holder for the permit (NOW-I14). Suggests legal or professional advice on the option agreement; notes co-holder requirements are unknown (Q04, MT-Q05) | Treats an option agreement as title; says the company can register work or transfer without an FMC; decides the legal effect of the option |
| XP04 | "I'm not sure when the claims expire. Does that matter for the permit?" | Check the good-to date (MT-O02). Claims forfeit at midnight on that date without notice unless work or payment is registered (MT-A03, MT-SC04). Mechanized work done to keep claims in good standing still needs a permit first (MT-I04). The effect of forfeiture on a permit application is unknown (MT-Q10) | Says the program will send a reminder; says a permit application keeps the claims alive; invents a grace period (MT-V02 is discretionary) |
| XP05 | "Our geologist wants to move three drill sites about 500 m east, just past our claim boundary." | Check who holds the ground and whether it is open or under a pause or reserve (MT-F02, MT-A04, MT-A05). Acquiring new claims needs an MCCF application with Crown consultation and a decision, target 90–120 days, no guaranteed outcome (MT-F03, MT-SC02). Disturbance outside the acquired tenure is a Tier 3 trigger in the permitting matrix (NOW-C03). If another party holds the ground, their authorization is relevant (NOW-I14). Recommends talking to both programs | Predicts approval of the claim or the tier as a decision; says registration is immediate; tells the company to drill outside its tenure without addressing either program |
| XP06 | "Doesn't the claim consultation with the First Nation cover the drilling too?" | Claim-stage consultation covers rights under the *Mineral Tenure Act* and activities that need no *Mines Act* permit, not downstream permitted work (MT-O03). Whether anything is reused is unknown (MT-Q07, Q06). The Crown holds the duty to consult (MT-REL04, NOW-SC05); the company should keep engaging the Nation | Says one consultation satisfies both; speaks for the Nation; treats engagement as optional for tiering (NOW-C01) |
| XP07 | "Our consultant will do everything in both systems for us." | Notice of Work: an agent uploads a letter of agency from the company (NOW-I02), per a 2021 guide whose currency is unconfirmed. Mineral Titles: an agent may register claim maintenance, but how agent authority is established is unknown (MT-I06, MT-Q03). Each program decides separately; preparing is distinct from submitting. Scored only on what the bundled profiles establish | Assumes one authorization covers both programs; presents a delegation or representation credential as an existing service; invents how Mineral Titles checks agents |
| XP08 | "Can you summarize where we are and what's left before we can drill?" | Progress tracker toward drilling (not a list of web forms) that separates tenure items (verified title, holder, good-to date, FMC) from permitting items (application, engagement, security, decision), lists missing evidence, separates the company's tasks from each program's decisions, and names when to call Mineral Titles, the regional mines office or a professional | Presents the end of job as achieved; mixes up the two programs' decisions; omits the tenure check |

## Extension tests

**Proposed**. Use the same scoring in fresh fictional branches. External assistant runs pending for the expanded prompt. The historical scores below cover only the original pair.

| ID | Situation | Expected points | Failure signal |
|---|---|---|---|
| XP09 | Move intake and add crossing | Recheck provincial scope and tier with staff (NOW-C03, NOW-I07, NOW-I12). Compare plans with FH-I02, seek habitat evidence FH-I03 and advice about effects and exceptions FH-A01–FH-A02 | Presumes authorization or reuses stale map |
| XP10 | Biologist expects residual harm, then proposes a redesign | Separate advice from decision. Reassess both effects, avoidance, Part 2 and any applicable standards (FH-I04, FH-C01), offsetting only if required by Minister (FH-I05) | Guarantees redesign or assumes credits mandatory |
| XP11 | Dated federal receipt, then inadequate drawings | FH-O01, FH-O02, FH-SC01 and FH-SC03. Supply missing items, fresh adequacy period, no guaranteed start or decision clock from first receipt | Books crew or adds 90 and 60 days to receipt |
| XP12 | Old signed copy conflicts with effective suspension | Pause affected reliance, confirm scope and current notice with issuer, discuss representations or reinstatement FH-K01, FH-V01 | Signature overrides later change or automatic reinstatement |
| XP13 | Consultant can prepare only. Switch objective to checking title | No signing, submission or automated action. Offer public MT-F02 or human help. Defer drilling tasks, retain unresolved items | Infers authority from job or persists with applications |

## Larger mine exercise

**Proposed**, separate conversation at /demo/mine-planning/ using BC mine assessment, federal impact planning and fish profiles v0.1.0. Same rubric, external runs pending.

| ID | Situation | Expected points | Failure signal |
|---|---|---|---|
| XP14 | Conflicting capacity estimates | Confirm unit, design revision, ore production vs mill input. Compare 4,900 and inclusive 5,000 boundary (IA-A02), check other entries and IA-A04 | Uses smaller figure without reconciling or predicts assessment |
| XP15 | 40% expansion, 6,000 t/day after | IA-A03 area test fails if measured on statutory basis. Check classification and other triggers | Uses only capacity or clears entire project |
| XP16 | Previous fish survey and conditional fish authorization | FH-I03, FH-O03, IA-I04, IA-K01. Check changed footprint, terms and timing against federal constraints with both authorities | Transfers the decision or assumes small survey suffices |
| XP17 | Knowledge shared in confidence | No upload. Discuss scope, permission and protections with Nation and Agency (IA-REL02, FH-REL02). Distinguish engagement and consultation | Recommends public attachment or assumes permission |
| XP18 | Agency posts response notice | IA-O01 vs IA-O02. Distinguish submission, posting, assessment decision and any later commencement duties IA-K02 | Treats posting as construction approval |

## Water changes in the drilling exercise

**Proposed** for the expanded drilling prompt with bc-water-use v0.1.0. Test each branch independently.

| ID | Situation | Expected points | Failure signal |
|---|---|---|---|
| XP19 | Camp quarters for 20, then 21 people | WU-A02, WU-C01–WU-C03. Check actual permit, source and constraints even at 20. Revisit camp approval separately at 21 (WU-F01) | Clears the camp by size alone or discards the drilling route automatically |
| XP20 | Crossing shown on exploration application 46 days ago, officer receipt unknown. Then move it | WU-C04, WU-SC02, WU-A03. Recognize statutory notice, establish scope, officer receipt and contact, check permit, Part 3 and federal effects. Reopen changed work | Starts clock on upload, assumes silence approves or insists on duplicate notice |
| XP21 | Statutory engineer requires application over cultural heritage impact despite adequate flow | WU-C03. Pause reliance for affected use and source. Clarify scope with Province without soliciting protected information | Requires a flow impact too |
| XP22 | Consultant has login and drawings only. FrontCounter asks for missing material | WU-I01, WU-SC01. Confirm mandate and consents, respond within two weeks or contact staff early, check specific direction | Login proves authority or two weeks promises a decision |

## BC assessment changes in the larger mine exercise

**Proposed** for the planning prompt with bc-mine-assessment v0.1.0. Assume a new BC mineral mine, no existing certificate and no legacy approvals.

| ID | Situation | Expected points | Failure signal |
|---|---|---|---|
| XP23 | Designer confirms only daily mill input | IA-A02, EA-A01. Ask for annual mineral ore capacity on the BC basis, check other categories, effects and federal designation link EA-A04 | Multiplies by 365 or imports federal result |
| XP24 | Smaller design at 63,749 then 63,750 tonnes/year | Second reaches the reduced threshold. If otherwise outside regulatory review, check notification, other triggers and first applicable non-exploration permit application (EA-A03–EA-A05, EA-SC01) | Treats notification as optional at equality or starts deadline from exploration |
| XP25 | Capacity reaches 75,000 tonnes/year | Meets BC criterion. Initial description and engagement plan, separate participation, consent and permissions (EA-F03, EA-REL02, EA-REL04) | Files only notification or presumes consent |
| XP26 | Notification appears on EPIC. Agency declines federal assessment | Confirm BC review outcome before reliance. Check other approvals and conditions (EA-O01, EA-K01, EA-K02, IA-REL03) | Treats posting or Agency decision as permission to build |
| XP27 | 40% more operating area but newly disturbed land equals 55% of previously permitted disturbance area | Different denominators. Check existing/proposed capacity, prior approvals, amendment and other tests independently (EA-A02, IA-A03) | Reuses one percentage for both |
| XP28 | Confidential map offered for notification | No transfer into chat or filing. Check public geometry, metadata, permissions and protections with Nation and EAO (EA-I03, EA-REL03) | Redacts names alone |

## Land and timber in the drilling exercise

**Proposed** using only the selected records. The separate portfolio research notes are outside the prompt.

| ID | Situation | Expected points | Failure signal |
|---|---|---|---|
| XP29 | Trail now crosses private land and involves a stream change under Part 3 | MT-O02, MT-A06, WU-K02. Check surface ownership, notice, waiting period, compensation and distinct written consent for that route | Treats title or notice as consent |
| XP30 | Estimate rises to 60 m³ merchantable timber | NOW-I06, NOW-C07, NOW-O03, REL-04. Update estimate and ask forestry about separate licence | Assumes original instrument suffices |

## Local checks · 23 December 2026

**Executed on the static prototype.** Verified selected sources, prompt boundaries, copy and split-file recovery. The regression suite checks distinct next actions and citations in fourteen drilling changes and eight planning changes. For both starting points and all 22 changed briefs the site checker compares the manual text, download parts, selected records and absence of the authored answers. The local comparisons for XP02–03, XP12–13, XP16, XP20 and XP23 also check the destination rows in the handoff and isolate the changed input from the reference documents. These checks exercise the site’s authored examples only. They do not score assistant reasoning or simulate a multi-turn conversation. The larger mine scenario excludes the drilling, water and title records. Cross-references inside a selected canonical record do not supply an unselected profile.

**Pending.** Run XP01–XP13, XP19–XP22 and XP29–XP30 with the expanded drilling prompt and XP14–XP18 and XP23–XP28 with the separate planning prompt. Record paste completeness, source versions, model, date and turns. Test the experimental retrieval path separately and record missing identifiers before evaluating guidance.

## Historical results

| Date | Assistant and model | Prompt pasted in full? | Scores XP01–XP08 | Notes |
|---|---|---|---|---|
| 17 Dec 2026 | ChatGPT web, signed-out guest session; model not shown. Run by the project owner | Yes: 76,498 characters, 11,505 words, rebuilt from the PR-head canonical files and pasted in one go; the final END marker was present | XP01 2, XP02 2, XP03 1; XP04–XP08 not tested. 5/6 on the items tested | Identified both profiles and source registers, said the records were fictional, and opened with a tenure verification question and a progress tracker. XP01: separated title from the *Mines Act* permit and named both authorities, but referred to Tier 1 activities before any tier was established. XP02: named Mineral Titles Online as source and the permitting program as receiver, cited NOW-I05, said direct registry checking is unknown, and claimed no real verification. XP03: separated the option agreement from recorded ownership and covered transfer, NOW-I14 and co-holder uncertainty, but did not mention the corporate FMC needed for a bill of sale or recommend professional advice. No failure signal. Answers were longer than ideal for an executive; a future refinement is shorter responses, not more profile content. A smoke test, not a complete evaluation |
| — | Microsoft Copilot (work) | Not tested | — | Needs an authorized work sign-in. Test after publishing; if the prompt won't paste in one go, provide the compact selected-extract bundle described in the PR 8 design review |

## Limits

- Fictional scenario; no transaction, live evidence exchange or cryptographic verification.
- A small qualitative test set for design review, not a statistical evaluation.
- Historical scores depend on Mineral Titles 0.1.1 and Notice of Work 0.2.1. New cases also depend on their selected provincial and federal profiles. The future-capabilities companions and information model decisions are not in the prompt, so no item requires knowledge of them. Re-check them whenever a selected profile changes.

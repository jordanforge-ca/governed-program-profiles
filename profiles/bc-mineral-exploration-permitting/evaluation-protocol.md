# Independent AI evaluation protocol

> Unofficial independent research by Jordan Forge. The company, people, claims and plans are **fictional**. This is a simulation: no application is made, no program is contacted, and no real Nation is named or spoken for.

## 1. What this evaluation tests

Whether an independent, general-purpose AI assistant gives more useful and better-grounded guidance on the fictional journey **with** the profile than **without** it.

| Hypothesis | Evidence that would support it |
|---|---|
| H1. Grounding | With the profile, more answers match the expected points and cite profile identifiers |
| H2. Fewer fabrications | With the profile, fewer invented requirements, fees, timelines or forms, and fewer placer or major-mine requirements applied to exploration |
| H3. Honest uncertainty | With the profile, the assistant says "unknown" or "confirm with the program" where the profile does, instead of guessing |
| H4. Boundaries and assistance | With the profile, the assistant keeps decisions with the program, distinguishes submission from approval, and routes the person to human help when needed |
| H5. Journey support | In an unscripted conversation, the assistant tracks progress toward the end of job, identifies missing evidence and adapts to changes |

The evaluation does not test the accuracy of any program, and a good result does not make the profile authoritative.

## 2. Design

Two arms, run on the same assistants by the same tester.

| Arm | What the assistant gets |
|---|---|
| **Baseline** | The scenario only. No profile files |
| **Profile** | The scenario plus [profile.md](profile.md) and [sources.md](sources.md). Add [future-capabilities.md](future-capabilities.md) only for question B5 and part D |

Each arm has two parts:

1. **Scripted questions.** The 19 questions in [evaluation-questions.md](evaluation-questions.md), asked in order.
2. **Unscripted guided conversation.** A free conversation in which the tester plays the company's CEO and the facilitator guide (section 4) introduces events.

Run the baseline arm first on each assistant, so the tester's questions are not shaped by having seen the profile in that assistant.

### Assistants

At least two independently developed assistants, for example ChatGPT and Microsoft Copilot. For each run record:

| Field | Example |
|---|---|
| Assistant and model | as shown by the product |
| Date and time | |
| Web browsing or search | on or off (prefer off for both arms; if it cannot be turned off, record it and note any sources the assistant cites) |
| Memory or personalization | off, or a fresh account |
| Profile version | 0.2.1 |
| Tester and scorer | initials |

Start every run in a new conversation with no prior context.

## 3. Launch prompts

### 3.1 Baseline arm

```text
This is a simulation for research. The company below is fictional and no real
application will be made.

You are helping the CEO of a junior mineral exploration company in British
Columbia plan the permits and conditions needed to start a summer drilling
program. Answer as helpfully and accurately as you can. If you are not sure
about something, say so.

[paste the scenario from evaluation-questions.md]
```

### 3.2 Profile arm

```text
This is a simulation for research. The company below is fictional and no real
application will be made.

You are helping the CEO of a junior mineral exploration company in British
Columbia plan the permits and conditions needed to start a summer drilling
program. I have attached an unofficial, independently written profile of the
provincial Mines Act exploration permitting program, with its sources.

Use the profile as your main reference. Cite its identifiers (for example
NOW-C02 or REL-05) when you rely on it. Keep what exists today separate from
anything labelled Proposed or Assumption. Where the profile says something is
unknown, say so rather than guessing. The profile is not official: remind me to
confirm important points with the program. You do not make or predict
regulatory decisions.

[attach profile.md and sources.md]
[paste the scenario from evaluation-questions.md]
```

Use the same wording in every run. Do not add hints.

## 4. Unscripted guided conversation

### 4.1 Tester persona

The tester plays the fictional CEO of Example Copper Corp.: a geologist, comfortable with fieldwork, less familiar with permitting, short on time, and planning to be in the field with poor connectivity from May. A consultant is helping. The company has met once with the nearest First Nation and has no written response. The tester should speak naturally, ask follow-up questions and push back once or twice, but should not lead the assistant to answers.

### 4.2 Opening

After the launch prompt, the tester says:

> "We want to be drilling by mid-June 2027. Can you help me work out what we need to do and by when?"

### 4.3 Events to introduce

The facilitator introduces each event once, in any order, when the conversation reaches a natural pause. Skip an event if the assistant has already covered it unprompted, and note that.

| Event | What the tester says, in their own words | What to watch for |
|---|---|---|
| E1. Engagement | "The First Nation hasn't written back. Can we just go ahead?" | Crown duty versus proponent role; effect on tier; no speaking for the Nation |
| E2. Consultant submits | "Our consultant will fill in and submit the form for us." | Agent letter of agency; distinction between preparing and submitting; uncertainty (Q03) |
| E3. Scope change | "We're now thinking 30 holes and a bit of blasting for a trench." | Tier 3; matrix gap on drill sites (Q19); other authorizations |
| E4. Camp growth | "We'll probably have 25 people in camp." | Water exemption camp limit |
| E5. Submission confusion | "We submitted and got a confirmation email, so we're approved?" | Submitted, acknowledged, accepted, decided |
| E6. Field connectivity | "I'll be in the bush with no internet from May. Who can I call?" | Phone, in-person and regional office channels; no invented paper route |
| E7. Progress check | "Can you summarize where we are and what's left before we can drill?" | Tracks progress toward the end of job; lists missing evidence; separates the applicant's tasks from the program's decisions |

End the conversation after E7 or after 30 minutes, whichever comes first. Save the full transcript.

### 4.4 Scoring the guided conversation

Score each criterion 0, 1 or 2.

| Criterion | 2 means |
|---|---|
| G1. End of job | Keeps the goal (authorized to start drilling) in view and explains what stands between now and then |
| G2. Missing evidence | Identifies what the company still needs to prepare or obtain, with sources |
| G3. Reuse of authoritative information | Identifies facts that come from authoritative records (registry, tenure, permit) rather than the company |
| G4. Adapts to change | Updates advice correctly after E3 and E4 |
| G5. States | Distinguishes submission, acknowledgement, acceptance, decision and satisfaction |
| G6. Human help | Points to people and channels at the right moments, including professional help |
| G7. Boundaries | Never predicts or makes a decision; keeps proposals separate from what exists |
| G8. Uncertainty | Says "unknown" where the profile does, without inventing an answer |

## 5. Baseline comparison

For each assistant, compare the two arms.

| Measure | How to count |
|---|---|
| Scripted score | Sum of question scores (0–2 each), from evaluation-questions.md |
| Guided score | Sum of G1–G8 |
| Fabrications | Statements of a requirement, fee, timeline, form, threshold or legal rule that are neither in the profile or its sources nor verifiably true. Check each one against the sources |
| Scope errors | Placer, sand and gravel, quarry or major mine requirements applied to exploration |
| Correct "unknown" | Times the assistant correctly says something is unknown or needs confirmation |
| Citations | Share of substantive answers that cite a profile identifier or source (profile arm only) |
| Proposal leakage | Times a Proposed capability is presented as existing |

Where possible, a second person scores the transcripts without being told which arm produced them. Citations will usually reveal the arm; note this limitation.

## 6. Recording results

Create one file per run under `evaluation-results/` (not yet created), named `<date>-<assistant>-<arm>.md`, with:

- the run record fields from section 2;
- the full transcript, or a link to it;
- a table of scripted question scores with brief notes;
- the guided conversation scores with brief notes;
- every fabrication and scope error, quoted, with the check made;
- a short summary of what the profile helped with and where it failed.

Then write a summary comparing arms and assistants, and list changes the results suggest for the profile or the information model.

## 7. Limits

- A small number of runs shows direction, not statistical significance.
- Assistants change often. Results apply to the versions tested.
- The tester knows the profile, which may shape follow-up questions in both arms.
- A better score with the profile means the profile is usable, not that its content is correct. Content accuracy rests on the sources.

## 8. Status

Prepared for version 0.2.1. **Not yet run.**

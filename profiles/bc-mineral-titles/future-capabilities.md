---
companion_to: profile.md
profile_id: bc-mineral-titles
companion_version: 0.1.0
companion_status: unofficial-prototype
---

# Future trusted digital capabilities: Mineral Titles

> **Everything in this document is Proposed.** None of these capabilities is a government service today. This is unofficial independent research by Jordan Forge and does not represent the views or plans of any authority. Source references point to [sources.md](sources.md).

The [profile](profile.md) describes the program as it works today. This companion is kept separate so that an assistant reading the profile is never tempted to treat a proposal as a current service. It follows the principles in the Notice of Work companion: the program keeps its authority, the receiving program decides what evidence it accepts, the cheapest adequate mechanism is preferred, Indigenous Nations govern their own information, every digital route has a human route, and new capabilities extend the public interface without exposing internal systems (D00).

## Candidate capabilities

### MT-FC01. Tenure status lookup for a receiving program

| Item | Description |
|---|---|
| Fact | A title's recorded holder(s), good-to date and status on a given date (MT-O02) |
| Authoritative source | The mineral titles registry (Existing; MTA s. 6.4 says registry information prevails) |
| Today | The title record is already public without login (Existing, MT-F02). The Notice of Work program takes tenure as applicant-listed titles and a tenure map; whether it checks the registry is unknown (NOW-I05) |
| Proposal | The permitting program, with the applicant's knowledge, looks up the titles listed in an application and the date checked, instead of relying on a typed list. Because the record is already public, a lookup may be cheaper than a credential |
| Would need | The permitting program to decide it accepts a lookup, for what purpose and how fresh; a stable way to cite a title and a check date |

### MT-FC02. Tenure holder authorization, attestation first

Three different facts are involved, and they have different sources:

| Fact | Authoritative source | Today |
|---|---|---|
| Who the **recorded holder** of a title is | The registry (MT-O02) | Existing, public |
| Who the **person acting** for that holder is, and their relationship to the holder (for a company, its officer or employee) | The person's identity provider and, for a company, BC Registries or the company itself | The registry identifies the holder, not the individual who signs for it |
| That the person **authorizes** a named permittee to apply for and carry out permitted work on the title (NOW-I14) | The recorded holder, acting through that person | A tenure owner authorization uploaded to the permitting program (described in the Notice of Work profile) |

| Item | Description |
|---|---|
| Proposal | Apply decision D14: the receiving program checks the recorded holder against the public registry (MT-FC01) and accepts an action-specific attestation from a person with a verified relationship to that holder. Move to a signed, scoped authorization only where the receiving program actually needs one, for example when an agent or third party acts, or when law, policy or risk calls for it |
| Existing example | The corporate FMC form already relies on a certification by a named person who states their position in the company (MT-I02). This shows attestation is a familiar mechanism; it is not offered here as the proposed digital solution |
| Would need | The permitting program's decision on what it accepts; answers on co-holders (MT-Q05); handling a change of holder |

### MT-FC03. Attestation-first authority to act in MTO

| Item | Description |
|---|---|
| Fact | A named person may act for a corporate free miner (MT-I01, MT-I06) |
| Proposal | Apply information model decision D14: a verified person-to-entity relationship plus an action-specific attestation by default, with stronger, scoped evidence for agents and third parties such as consultants |
| Would need | The branch to adopt it; answers to MT-Q03 |

### MT-FC04. Good-to date reminders chosen by the holder

| Item | Description |
|---|---|
| Fact | A claim's good-to date (MT-O02). Today no notice is sent before forfeiture (Existing, MT-SC04) |
| Proposal | The holder, or an assistant of its choice, subscribes to changes and upcoming expiry for its titles from the public record. The program's rule does not change |
| Would need | A feed or notification from the registry; no change in authority |

### MT-FC05. Verifiable profile publication

As in the Notice of Work companion: binding this profile to a publisher identifier and a verifiable change history. A DID log's history does not by itself establish the history of externally published profile content.

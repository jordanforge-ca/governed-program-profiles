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

### MT-FC02. Tenure holder authorization as a verifiable statement

| Item | Description |
|---|---|
| Fact | The recorded holder authorizes a named permittee to apply for and carry out permitted work on its title (NOW-I14) |
| Authoritative source | The recorded holder, whose identity the registry establishes |
| Proposal | The holder issues a signed, scoped authorization that the permitting program can check against the registry's record of who holds the title, replacing an uploaded letter |
| Would need | The permitting program's acceptance; a decision on co-holders (MT-Q05); revocation when title changes hands |

### MT-FC03. Attestation-first authority to act in MTO

| Item | Description |
|---|---|
| Fact | A named person may act for a corporate free miner (MT-I01, MT-I06) |
| Proposal | Apply information model decision D14: a verified person-to-entity relationship plus an action-specific attestation by default, with stronger, scoped evidence for agents and third parties such as consultants |
| Would need | The branch to adopt it; answers to MT-Q03 |

### MT-FC04. Good-to date reminders chosen by the holder

| Item | Description |
|---|---|
| Fact | A claim's good-to date (MT-O02). Today no notice is sent before forfeiture (Existing, MT-SC05) |
| Proposal | The holder, or an assistant of its choice, subscribes to changes and upcoming expiry for its titles from the public record. The program's rule does not change |
| Would need | A feed or notification from the registry; no change in authority |

### MT-FC05. Verifiable profile publication

As in the Notice of Work companion: binding this profile to a publisher identifier and a verifiable change history. A DID log's history does not by itself establish the history of externally published profile content.

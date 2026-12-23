# What can travel with a shipment of copper?

**Proposed illustration.** A buyer asks whether a lot came from the facility named in a permit. The producer could share evidence linking the lot, the facility and the permit holder. That alone cannot show that operations satisfied all conditions or that the buyer's standard was met.

## Start with who can speak for whom

**Existing schemas**, checked 23 December 2026. No cards integrated or issued here.

- BC's [Digital Services Card bundle](https://github.com/bcgov/aries-oca-bundles/blob/f17aa34e8d732a59a87d0a851cc0970553a13afa/OCABundles/schema/bcgov-digital-trust/IAS/digital-services-card/OCABundle.json) describes natural-person identity including given names, surname, birth date, picture and expiry. A project asking for a name need not assume it should receive the picture or address.
- The [Digital Business Card bundle](https://github.com/bcgov/aries-oca-bundles/blob/f17aa34e8d732a59a87d0a851cc0970553a13afa/OCABundles/schema/bcgov-digital-trust/bc-registries/business-card/OCABundle.json) relates the identified person's legal name to the registered legal entity, including business name, identifier, status and role. Its metadata describes affiliation. It cannot by itself establish a mandate for a particular signature. Neither schema demonstrates acceptance by a mining program.
- **Proposed** third reusable foundation, verifiable property ownership. Check the applicable land registry, parcel, current owners, restrictions and permission for the particular action. Keep mineral tenure, occupancy, business affiliation, representation and ownership separate.

**Proposed practice.** For an officer with a suitably assured current relationship, ask for an action-specific attestation where the recipient permits (D14). Bind the person, entity, action, recipient, transaction and time. The attestation records an assertion. Check stronger authority where risk or rules require, and scoped delegation for a consultant. An assistant helping prepare a draft cannot sign by implication.

## Choose how to check a fact

**Proposed practice under D15.** A profile can tell you where to look. Trust comes from the source, the evidence and the recipient's checks.

| Situation | Proportionate path | If it fails |
|---|---|---|
| Who holds the claim today? | Compare the current registry entry with the assertion and map (MT-O02, NOW-I05). Record when checked. | Resolve conflicts with the holder and registry before relying on the claim. Direct acceptance by the recipient is unknown. |
| Can the producer carry a fact to a buyer? | With lawful permission, present the minimum claim in a verifiable credential. Check issuer mandate, proof, subject and presenter binding, time, status, scope and recipient policy. | Decline reuse. Offer a source check or assisted review. A valid signature on an old permit survives a later suspension. |
| Which rules informed a decision? | Save the precise release and check its [publication history](publication.md) separately from evidence about the applicant. | Ask the publisher about gaps or conflicting versions. Reassess the advice against current rules. |

## A concrete bridge to market

**Existing code, checked 23 December 2026.** BC's [UNTP Publisher Service](https://github.com/bcgov/untp-publisher-service/tree/2a349e90e4e2bbd8c09718466aedf1da5e92df2e) contains a [BCMinesActPermitCredential v1.1 input schema](https://github.com/bcgov/untp-publisher-service/blob/2a349e90e4e2bbd8c09718466aedf1da5e92df2e/configs/credentials/BCMinesActPermitCredential/v1.1/data.schema.json) requiring permit identifier and issuance date, permittee name and identifier, and mine name and identifier. Commodities are optional. Its [client notes](https://github.com/bcgov/untp-publisher-service/blob/2a349e90e4e2bbd8c09718466aedf1da5e92df2e/docs/clients.md) describe mapping facility, products and evidence. The repository includes [0.7.0 conformity and identity material](https://github.com/bcgov/untp-publisher-service/tree/2a349e90e4e2bbd8c09718466aedf1da5e92df2e/backend/untp/bundled/v0.7.0/schemas). This is evidence of implementation work only. Coverage of exploration permits, production availability, authority, issuance, conformance and buyer acceptance were not verified.

**Existing specifications, checked 23 December 2026.** The [UNTP successor repository](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/blob/37eac50dbf850dec6facd93e65077308320743a4/website/src/config/versions.ts) labels 0.7.0 the latest pilot, 0.6.0 unmaintained and the unversioned work in progress for testing. It marks public review closed and names 1.0 as a target. Use the pinned [0.7.0 component index](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/blob/37eac50dbf850dec6facd93e65077308320743a4/website/versioned_docs/version-0.7.0/specification/index.md) and [pilot notice](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/blob/37eac50dbf850dec6facd93e65077308320743a4/website/versioned_docs/version-0.7.0/_disclaimer.mdx). A [comparison of the actual files](market-schema-check.md) found two matching conformity schemas and a required identity field that differs despite the shared version number.

**Proposed links for a future lot, after separately resolving construction and operating permissions.**

| Contributor | Possible evidence | Question for the recipient |
|---|---|---|
| Registry | Digital Identity Anchor linking a registered identity to a decentralized identifier | Is this the same operator? This differs from a person's business affiliation. |
| Operator | Digital Facility Record linked to the mine and independently checkable rights and permits | Is the right current for that site, holder, period and activity? |
| Independent assessor | Conformity Credential scoped to criteria from a Conformity Vocabulary Catalog and supporting evidence | Which measures were assessed, by whom and for what period? |
| Producer, processor and carrier | Digital Traceability Event records linking inputs, outputs and movement | What happened at a split or blend? Check quantities, allocation rules and chain of custody before carrying claims forward. |
| Shipper | Digital Product Passport for the lot linking relevant claims | What does the contract require, what does the destination jurisdiction require and which evidence will each accept? |

An independent supplier could build a reconciliation service for mixed lots without owning a government program or taking over a buyer's decision. Keep commercial terms, precise locations and protected knowledge out of public histories. Program profiles describe the interfaces that supply or require evidence. Product records have their own publishers and models.

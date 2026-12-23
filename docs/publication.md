# Can I trust the copy I saved?

**Local experiment · 23 December 2026.** A fictional survey desk adds observation dates to its offer. An older copy still matches the first publication exactly. Can someone tell that it belongs to an earlier release? Yes, given a trusted publisher identifier and saved release references. The most revealing result is that an authentic first entry alone also verifies. You need independent knowledge of the later release to spot the omission.

## Try it offline after installing dependencies

From the repository, with Node 24 (tested on 24.22.3) and npm:

```sh
cd site/experiment
npm ci --ignore-scripts --no-audit --no-fund
npm test
```

The [test and fixtures](../site/experiment/publication.test.js) use a fresh in-memory Ed25519 key per publisher. Nothing is served, signed for government or added to the generated site. Only this write-up is public site content. Times are fixed fictional inputs. The expected result is seven passes, with new identifiers each run.

## What the verifier checks

**Existing experiment.** This tests option A from the [original design](../profiles/bc-mineral-exploration-permitting/future-capabilities.md). Git records editing and review. This experiment separately authenticates a release commitment in signed identifier history. There is no standalone Markdown signature, credential issuance or claim that the real catalogue is signed.

1. Create a did:webvh v1.0 identifier for research.example. The signed initial document and one authorized update each carry a single local service named `#profile`. Its endpoint includes fixture ID, semantic version and the hexadecimal SHA-256 digest of the exact Markdown bytes including front matter and final newline. This URL is a lab convention, never dereferenced. A generic file URL alone would leave the content mutable.
2. Save the full publisher DID and both log version IDs separately at publication. In this simulation the test harness supplies these pins out of band. In practice obtaining trustworthy pins is an unsolved governance and distribution question. Trusting pins supplied alongside untrusted content would be circular.
3. Use the library's verifier to resolve the entire supplied log, rejecting errors including partial resolution. Compare publisher, head and ordered versions. Resolve the requested historical version, check the identifier and active state, then compare its signed endpoint against the expected fixture header and freshly hashed bytes. The log version identifies a DID document state. The profile version identifies a business release.
4. Continuity here means the update was authorized under the log rules. The experiment uses one update key throughout. A signature cannot establish legal authority, authorship by a named human, factual accuracy, a trustworthy clock, continuing permit validity or absence of compromise.

| Executed check | Observed result |
|---|---|
| Two releases | Both resolved under one DID and matched their respective bytes |
| Extra newline or old file against new version | Rejected at byte binding |
| Second valid publisher using the same domain | Passed under its own pins, rejected under the first publisher's DID |
| Altered service or spliced history | Rejected during resolution |
| Genuine first entry alone | Resolved as a valid prefix, rejected against saved head |
| Proof copied from previous version | Rejected during resolution |
| Implicit services | Resolver returned file root and whois.vp URL. No presentation fetched or verified |

This couples every publication to a DID update and pins an exact snapshot. It cannot discover a withheld release beyond that snapshot, detect all equivocation or scale to many profiles without operational cost. No key rotation, witnesses, migration, deactivation workflow, online resolution, independent implementation comparison or security audit tested.

## What the specifications actually cover

**Existing references**, read 23 December 2026 at the linked revisions.

- [Verifiable History Log (VH Log) v0.1](https://github.com/decentralized-identity/vhlog/tree/d77b7f180788a08d65c539dd36c99d97cb8fd89f) is an editors’ draft with an explicit warning against implementation yet. A chained log records signed changes to JSON state and management parameters. An extension defines the object, location and interpretation. It generalizes work on did:webvh. This does not make the existing DID method dependent on it.
- The [non-normative examples](https://github.com/decentralized-identity/vhlog/tree/d77b7f180788a08d65c539dd36c99d97cb8fd89f/examples) include **doc-vh** v0.1 (register of versions, status, per-file multihashes and locations), **whois-vh** v0.1 (history of presentations) and a did:vh example. The standalone [did:vh v0.1](https://github.com/decentralized-identity/didvh/tree/cc2eff6ca7be867020a0b517e57e8391f01051dd) draft omits a web location. The examples illustrate possible extensions without making those standalone specifications normative VH Log extensions. No conformance to these drafts is claimed.
- [did:webvh v1.0](https://github.com/decentralized-identity/didwebvh/tree/f43709a64ae3e570eb2a6a111c88dafea80f58fb/spec-v1.0) records DID documents and control parameters in did.jsonl, with a self-certifying identifier, chained entries and authorized proofs. Path handling is optional. The [v1.0 path rules](https://github.com/decentralized-identity/didwebvh/blob/f43709a64ae3e570eb2a6a111c88dafea80f58fb/spec-v1.0/specification.md) and [v1.1 editors’ draft](https://github.com/decentralized-identity/didwebvh/tree/f43709a64ae3e570eb2a6a111c88dafea80f58fb/spec-v1.1) describe implicit files and whois services. The [v2.0-alpha editors’ draft](https://github.com/decentralized-identity/didwebvh/tree/f43709a64ae3e570eb2a6a111c88dafea80f58fb/spec) removes those defaults.
- Under the v1.0 default, dereferencing the DID path `/whois` can locate a controller-signed verifiable presentation with at least one credential whose subject ID is the DID. A relying party must still verify presentation and credential proofs, issuer authority, purpose, scope, status and dates. An endpoint establishes none of that. No recognized mandate issuer was assumed here.
- [didwebvh-ts](https://github.com/decentralized-identity/didwebvh-ts/tree/fd5a10b0c656347de95c9e44a05920e50fc27870) 3.2.1 targets v1.0 only (Apache-2.0). Signer adapter follows its [example generator](https://github.com/decentralized-identity/didwebvh-ts/blob/fd5a10b0c656347de95c9e44a05920e50fc27870/scripts/generate-examples.ts) using disposable keys and @noble/curves 2.4.0 (MIT). See [locked package versions, integrity and licences](../site/experiment/package-lock.json). The [VH Log licence](https://github.com/decentralized-identity/vhlog/blob/d77b7f180788a08d65c539dd36c99d97cb8fd89f/LICENSE.md) distinguishes specification patent policy from source code licensing. No draft algorithms implemented here.

**Proposed next test.** Compare a separately signed release manifest against doc-vh when stable libraries and vectors exist. Pin the publisher independently, address each media representation separately, test competing histories with independent observers, and check that an expired or revoked mandate blocks reliance even when every byte still verifies. Keep personal and restricted information out of durable public logs.

// Copyright 2026 Jordan Forge
// SPDX-License-Identifier: Apache-2.0
// Offline fixtures only. No persistent key, remote resolution or production trust.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { test } from 'node:test';
import { ed25519 } from '@noble/curves/ed25519.js';
import {
  createDID, updateDID, resolveDIDFromLog, MultibaseEncoding,
  multibaseEncode, prepareDataForSigning, defaultVerifier,
} from 'didwebvh-ts';

const host = 'research.example';
const profile = (version, offer) => Buffer.from(
  `---\nprofile_id: sample-survey\nprofile_version: ${version}\npublisher: Example Research\n---\n\n# Fictional survey desk\n\n${offer}\n`
);
const first = profile('0.1.0', 'Ask for a survey map.');
const second = profile('0.2.0', 'Ask for a survey map and observation dates.');

// This lab binds one specific profile to one service, using option A.
// The version is read from the exact fixture header, never an HTTP filename.
function endpoint(bytes) {
  const match = /^---\nprofile_id: sample-survey\nprofile_version: (\d+\.\d+\.\d+)\npublisher: Example Research\n---\n/.exec(bytes.toString());
  assert.ok(match, 'unexpected fixture header');
  const digest = createHash('sha256').update(bytes).digest('hex');
  return `https://${host}/sample-survey/${match[1]}/sha256/${digest}.md`;
}

function document(bytes) {
  return {
    '@context': ['https://www.w3.org/ns/did/v1'],
    id: '{DID}',
    service: [{ id: '{DID}#profile', type: 'https://research.example/ProfileRelease',
                serviceEndpoint: endpoint(bytes) }],
  };
}

// Adapter follows didwebvh-ts scripts/generate-examples.ts (Apache-2.0).
// The library constructs the proof input and verifies the signed entries.
async function publish() {
  const { secretKey, publicKey } = ed25519.keygen();
  const encode = bytes => multibaseEncode(bytes, MultibaseEncoding.BASE58_BTC);
  const key = encode(Uint8Array.of(0xed, 0x01, ...publicKey));
  const signer = {
    getVerificationMethodId: () => `did:key:${key}#${key}`,
    async sign({ document, proof }) {
      const input = await prepareDataForSigning(document, proof);
      return { proofValue: encode(ed25519.sign(input, secretKey)) };
    },
  };
  const initial = await createDID({
    address: host, signer, updateKeys: [key], verifier: defaultVerifier,
    created: '2026-01-01T00:00:00Z', didDocument: document(first),
  });
  const { log } = await updateDID({
    log: initial.log, signer, verifier: defaultVerifier,
    updated: '2026-01-02T00:00:00Z', didDocument: document(second),
  });
  // Model an independently retained publisher ID and release checkpoints.
  const pin = { did: initial.did, versions: log.map(entry => entry.versionId) };
  return { pin, log: log.map(entry => JSON.parse(JSON.stringify(entry))) };
}

async function verify(log, pin, bytes, version) {
  // Check the whole supplied history first. Reject even a partial result with
  // a resolution error. This lab expects exactly the two pinned releases.
  const resolved = await resolveDIDFromLog(log);
  assert.ok(!resolved.didResolutionMetadata.error && resolved.didDocument, 'invalid history');
  assert.equal(resolved.didDocument.id, pin.did, 'unexpected publisher');
  assert.equal(resolved.didDocumentMetadata.versionId, pin.versions.at(-1), 'unexpected head');
  assert.deepEqual(log.map(entry => entry.versionId), pin.versions, 'unexpected history');
  assert.ok(pin.versions.includes(version), 'unknown release');
  const { didDocument, didDocumentMetadata, didResolutionMetadata } =
    await resolveDIDFromLog(log, { versionId: version });
  assert.ok(!didResolutionMetadata.error && didDocument && !didDocumentMetadata.deactivated);
  assert.equal(didDocument.id, pin.did);
  assert.equal(didDocumentMetadata.versionId, version);
  const services = didDocument.service.filter(s => s.id === pin.did + '#profile');
  assert.equal(services.length, 1);
  assert.equal(services[0].serviceEndpoint, endpoint(bytes), 'wrong release bytes');
  return didDocument;
}

const { log, pin } = await publish();
const [v1, v2] = pin.versions;

test('resolve two distinct releases with one pinned DID', async () => {
  await verify(log, pin, first, v1);
  await verify(log, pin, second, v2);
  assert.notEqual(v1, v2);
});

test('reject one extra newline and a mismatched version', async () => {
  await assert.rejects(verify(log, pin, Buffer.concat([second, Buffer.from('\n')]), v2), /wrong release bytes/);
  await assert.rejects(verify(log, pin, first, v2), /wrong release bytes/);
});

test('reject an independently valid publisher at the same domain', async () => {
  const other = await publish();
  await verify(other.log, other.pin, second, other.pin.versions[1]);
  await assert.rejects(verify(other.log, pin, second, v2), /unexpected publisher/);
});

test('reject modified signed state and an inconsistent history', async () => {
  const changed = structuredClone(log);
  changed[1].state.service[0].serviceEndpoint = endpoint(first);
  await assert.rejects(verify(changed, pin, first, v2), /invalid history/);
  await assert.rejects(verify([log[0], (await publish()).log[1]], pin, second, v2), /invalid history/);
});

test('an authentic prefix still resolves but fails the saved head check', async () => {
  const prefix = log.slice(0, 1);
  assert.equal((await resolveDIDFromLog(prefix)).didDocumentMetadata.versionId, v1);
  await assert.rejects(verify(prefix, pin, first, v1), /unexpected head/);
});

test('a proof from another version does not authenticate this entry', async () => {
  const swapped = structuredClone(log);
  swapped[1].proof = swapped[0].proof;
  await assert.rejects(verify(swapped, pin, second, v2), /invalid history/);
});

test('v1 resolution adds discovery endpoints without fetching a presentation', async () => {
  const doc = await verify(log, pin, second, v2);
  const endpointFor = fragment => doc.service.find(s => s.id.endsWith(fragment)).serviceEndpoint;
  assert.equal(endpointFor('#whois'), 'https://research.example/whois.vp');
  assert.equal(endpointFor('#files'), 'https://research.example/');
});

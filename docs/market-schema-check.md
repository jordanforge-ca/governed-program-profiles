# Can two records marked 0.7.0 travel together?

**Existing research result · 23 December 2026.** A buyer using the UNTP pilot schema could reject an identity record that passes the corresponding BC schema. The two files require different names for the same kind of information. This is a comparison of public files, with fictional test data. It does not establish which files a running service uses.

## Sources and comparison

Checked 23 December 2026 against BC's publisher service at commit `2a349e9` and the UN/CEFACT [0.7.0 pilot](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/blob/37eac50dbf850dec6facd93e65077308320743a4/website/src/config/versions.ts) at `37eac50`. Download the raw JSON from each pair below. The [Conformity Credential documentation](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/blob/37eac50dbf850dec6facd93e65077308320743a4/website/versioned_docs/version-0.7.0/specification/ConformityCredential.md) names the component. Its JSON schema uses `DigitalConformityCredential` in the default type array.

| File | BC source | UNTP source | Observed |
|---|---|---|---|
| ConformityCredential.json | [BC](https://raw.githubusercontent.com/bcgov/untp-publisher-service/2a349e90e4e2bbd8c09718466aedf1da5e92df2e/backend/untp/bundled/v0.7.0/schemas/ConformityCredential.json) | [UNTP](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/raw/37eac50dbf850dec6facd93e65077308320743a4/artefacts/schema/v0.7.0/dcc/ConformityCredential.json) | Identical, 44,898 bytes |
| ConformityAttestation.json | [BC](https://raw.githubusercontent.com/bcgov/untp-publisher-service/2a349e90e4e2bbd8c09718466aedf1da5e92df2e/backend/untp/bundled/v0.7.0/schemas/ConformityAttestation.json) | [UNTP](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/raw/37eac50dbf850dec6facd93e65077308320743a4/artefacts/schema/v0.7.0/dcc/ConformityAttestation.json) | Identical, 31,676 bytes |
| DigitalIdentityAnchor.json | [BC](https://raw.githubusercontent.com/bcgov/untp-publisher-service/2a349e90e4e2bbd8c09718466aedf1da5e92df2e/backend/untp/bundled/v0.7.0/schemas/dia/DigitalIdentityAnchor.json) | [UNTP](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/raw/37eac50dbf850dec6facd93e65077308320743a4/artefacts/schema/v0.7.0/dia/DigitalIdentityAnchor.json) | Different. Embedded RegisteredIdentity differs and rendering fields differ |
| RegisteredIdentity.json | [BC](https://raw.githubusercontent.com/bcgov/untp-publisher-service/2a349e90e4e2bbd8c09718466aedf1da5e92df2e/backend/untp/bundled/v0.7.0/schemas/dia/RegisteredIdentity.json) | [UNTP](https://opensource.unicc.org/un/unece/uncefact/spec-untp/-/raw/37eac50dbf850dec6facd93e65077308320743a4/artefacts/schema/v0.7.0/dia/RegisteredIdentity.json) | Different. BC requires `schemeId`, UNTP requires `idScheme` |

## Reproduce the identity check

Compare each downloaded pair as bytes. Save the last pair as `bc.json` and `untp.json`. Run this optional example with Python 3.12 and `jsonschema` 4.26.0, separate from the site build. It checks the standalone subject only, using Draft 2020-12 without optional format checking.

```python
import json
from pathlib import Path
from jsonschema import Draft202012Validator

record = {
    "id": "did:web:example.invalid",
    "registeredName": "Example Copper Corp.",
    "registeredId": "EX-01",
    "registeredDate": "2026-12-01",
    "registerType": "business",
}
scheme = {"id": "https://example.invalid/register", "name": "Example"}
for source, expected in [("bc", "schemeId"), ("untp", "idScheme")]:
    schema = json.loads(Path(source + ".json").read_bytes())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    for field in ("schemeId", "idScheme"):
        errors = list(validator.iter_errors({**record, field: scheme}))
        assert [e.message for e in errors] == (
            [] if field == expected else [f"'{expected}' is a required property"]
        )
```

**Observed.** Each single-field variant passed its corresponding schema and failed the other on the missing required property. This does not test a complete credential, issuer authority, proof, status, presentation, cross-version migration or purchasing policy.

**Proposed handoff.** Agree on the exact schema and evidence the buyer accepts before requesting a credential. Preserve the issuer's original. If a different representation is required, ask the issuer for a compatible one. Renaming a field locally cannot carry the issuer's assurance over to a changed document. See the [market example](evidence.md).

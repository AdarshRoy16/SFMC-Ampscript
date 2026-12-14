# DecryptSymmetric

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Restore text using the exact encryption settings.

## Syntax

```ampscript
DecryptSymmetric(encryptedData, encryptionAlgorithm, passwordExternalKey, passwordValue, saltExternalKey, saltValue, ivExternalKey, ivValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `encryptedData` | string | Required | Ciphertext produced with matching algorithm, password, salt, and IV. |
| `encryptionAlgorithm` | string | Required | aes, des, or tripledes; DES/TripleDES mode and padding options must match on decrypt. |
| `passwordExternalKey` | string | Required position; null allowed for unused key/value alternative | Key Management password external key; null when passing a direct password instead. |
| `passwordValue` | string | Required position; null allowed for unused key/value alternative | Direct password value; null when using passwordExternalKey. |
| `saltExternalKey` | string | Required position; null allowed for unused key/value alternative | Key Management salt external key; null when passing direct salt. |
| `saltValue` | string | Required position; null allowed for unused key/value alternative | Direct salt: 8 bytes represented by 16 hex characters; null when using a key reference. |
| `ivExternalKey` | string | Required position; null allowed for unused key/value alternative | Key Management IV external key; null when passing a direct IV. |
| `ivValue` | string | Required position; null allowed for unused key/value alternative | Direct IV: 16 bytes represented by 32 hex characters; null when using a key reference. |

## Return value

Plaintext string; shipment:A-204 after the demonstrated round trip.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @cipher, @plain, @null
SET @cipher = EncryptSymmetric("shipment:A-204", "aes", "demo-password", @null, "demo-salt", @null, "demo-iv", @null)
SET @plain = DecryptSymmetric(@cipher, "aes", "demo-password", @null, "demo-salt", @null, "demo-iv", @null)
Output(v(@plain))
]%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; external compatibility and account Key Management configuration require separate testing.

## Edge cases and common errors

Create the three demo Key Management entries first; @null is an unset variable. Supply key references or direct values, with unused alternatives null. Salt is 8 bytes of hex; IV is 16 bytes of hex. AES, DES, and TripleDES are supported; mode/padding must match. Do not assume compatibility with another crypto library. Salesforce explicitly limits these functions to Engagement data and does not support third-party encryption interoperability. For DES/TripleDES, mode options are cbc (default), cfb, cts, ecb, ofb; padding options are pkcs7 (default), ansix923, iso10126, none, zeros.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-encryption/mc-ampscript-reference-encryption-decrypt-symmetric.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

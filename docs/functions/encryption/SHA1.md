# SHA1

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Produce a deterministic fingerprint of text.

## Syntax

```ampscript
SHA1(stringToConvert, charSet)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `stringToConvert` | string | Required | Text whose encoded bytes are hashed. |
| `charSet` | string | Optional | UTF-8 (default) or UTF-16; different encodings produce different byte sequences. |

## Return value

Hexadecimal 160-bit digest text.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=SHA1("order:A-204", "UTF-8")=%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; external compatibility and account Key Management configuration require separate testing.

## Edge cases and common errors

Default encoding is UTF-8; UTF-16 changes the digest. Hashing is not encryption or a password-storage scheme. MD5 and SHA-1 are unsuitable where collision resistance is required.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-encryption/mc-ampscript-reference-encryption-sha1.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# Base64Encode

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Encode a small UTF-8 payload for transport.

## Syntax

```ampscript
Base64Encode(stringToEncode, characterEncoding)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `stringToEncode` | string | Required | Plain text to encode as Base64. |
| `characterEncoding` | string | Optional | Character encoding: ASCII, UTF-7, UTF-8, UTF-16, or UTF-32. Specify explicitly for predictable round trips. |

## Return value

Base64 text representing the input bytes.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Base64Encode("order:A-204", "UTF-8")=%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; external compatibility and account Key Management configuration require separate testing.

## Edge cases and common errors

Encoding is reversible and offers no confidentiality. Specify the same character encoding on decode.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-base64-encode.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

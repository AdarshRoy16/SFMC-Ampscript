# Base64Decode

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Restore text from a known Base64 payload.

## Syntax

```ampscript
Base64Decode(stringToDecode, [characterEncoding], [abortSendOnFail])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `stringToDecode` | string | Required | Base64 text to decode. |
| `characterEncoding` | string | Optional | Character encoding: ASCII, UTF-7, UTF-8, UTF-16, or UTF-32. Specify explicitly for predictable round trips. |
| `abortSendOnFail` | boolean | Optional | Email decode-error behavior: 1 (default) aborts; 0 continues. |

## Return value

Decoded text; Hi here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Base64Decode("SGk=", "UTF-8", 0)=%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; external compatibility and account Key Management configuration require separate testing.

## Edge cases and common errors

The third argument controls email failure behavior: default 1 aborts on failure; 0 continues. Official syntax omits this documented argument; use the corrected signature below.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-base64-decode.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

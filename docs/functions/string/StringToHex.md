# StringToHex

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Inspect the encoded bytes of a short text value.

## Syntax

```ampscript
StringToHex(sourceString, charSet)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `sourceString` | string | Required | Original text to inspect or transform; unchanged source remains available to the caller. |
| `charSet` | string | Optional | UTF-8 (default) or UTF-16; different encodings produce different byte sequences. |

## Return value

Hexadecimal text; 4869 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=StringToHex("Hi", "UTF-8")=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

UTF-8 is the default; UTF-16 yields different bytes. Hex encoding does not protect a secret.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-to-hex.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

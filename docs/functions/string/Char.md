# Char

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Insert a repeated character without storing a long literal.

## Syntax

```ampscript
Char(characterCode, numRepetitions)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `characterCode` | string | Required | Character code for the character to emit. |
| `numRepetitions` | number | Optional | Number of repetitions; default 1 when omitted. |

## Return value

Text; ***** here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Char(42, 5)=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

Supports extended ASCII codes 0–255. A line-feed character does not create an HTML line break.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-char.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

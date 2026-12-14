# Substring

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Extract the year portion of an ISO-style reference.

## Syntax

```ampscript
Substring(sourceString, startPosition, substringLength)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `sourceString` | string | Required | Original text to inspect or transform; unchanged source remains available to the caller. |
| `startPosition` | number | Required | 1-based character offset at which extraction begins. |
| `substringLength` | number | Optional | Maximum characters to take; omit to read through the end. |

## Return value

Text; 2026 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Substring("2026-11-20", 1, 4)=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

Positions start at 1. Omitting length takes the remainder; starting beyond the string returns empty text.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-substring.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

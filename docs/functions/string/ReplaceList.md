# ReplaceList

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Normalize several separators to one character.

## Syntax

```ampscript
ReplaceList(sourceString, replacementString, searchString1, [searchString2], ...)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `sourceString` | string | Required | Original text to inspect or transform; unchanged source remains available to the caller. |
| `replacementString` | string | Required | Replacement text; ReplaceList uses it for every listed search string. |
| `searchString1` | string | Required | Literal substring to replace; ReplaceList accepts further search strings. |

## Return value

Text; red,blue,green here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=ReplaceList("red;blue|green", ",", ";", "|")=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

The replacement is the second argument; every subsequent search string uses that same replacement.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-replace-list.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# ProperCase

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Present a simple location name with initial capitals.

## Syntax

```ampscript
ProperCase(sourceString)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `sourceString` | string | Required | Original text to inspect or transform; unchanged source remains available to the caller. |

## Return value

Text; North Harbour here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=ProperCase("north harbour")=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

This is mechanical capitalization; it cannot infer personal-name preferences, acronyms, or brand spelling.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-propercase.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

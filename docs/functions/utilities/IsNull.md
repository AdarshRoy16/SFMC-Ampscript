# IsNull

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Distinguish an unset value from an empty string.

## Syntax

```ampscript
IsNull(valueToTest)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `valueToTest` | string | Required | Value to test specifically for null, rather than empty text. |

## Return value

Boolean; true for the unset variable.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @unassigned
Output(IsNull(@unassigned))
]%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

An empty string is not null. Use Empty when both cases should receive the same fallback.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-is-null.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

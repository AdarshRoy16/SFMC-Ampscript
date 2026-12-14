# Empty

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Choose a fallback for absent text.

## Syntax

```ampscript
Empty(variable)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `variable` | string | Required | Value to test for null/empty; use a variable for portability to Next. |

## Return value

Boolean; true for null or an empty string.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @label
SET @label = ""
IF Empty(@label) THEN
 SET @label = "Standard delivery"
ENDIF
Output(v(@label))
]%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

Whitespace is not an empty string: trim first if appropriate. Next requires a variable argument.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-empty.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# IIf

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Select between two simple display values.

## Syntax

```ampscript
Iif(condition, valueIfTrue, valueIfFalse)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `condition` | string | Required | Boolean expression evaluated for branch selection. |
| `valueIfTrue` | string | Required | Value selected for a true/false condition, respectively. |
| `valueIfFalse` | string | Required | Value selected for a true/false condition, respectively. |

## Return value

The chosen value; Free delivery here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=IIf(12 >= 10, "Free delivery", "Delivery fee applies")=%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

Use IF blocks to guard risky calls or side effects. Do not assume an unselected argument protects an invalid function call.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-iif.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

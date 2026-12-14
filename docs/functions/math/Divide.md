# Divide

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Calculate an average cost per item.

## Syntax

```ampscript
Divide(dividend, divisor)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dividend` | number | Required | Number being divided. |
| `divisor` | number | Required | Nonzero number to divide by. |

## Return value

Number; 12 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Divide(96, 8)=%%
```

## Context and restrictions

Server-side expression evaluation in Engagement messages and pages; input must have a compatible numeric representation.

## Edge cases and common errors

Check the divisor before calling. Zero is invalid; use IF rather than relying on an alternate IIf branch.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-math/mc-ampscript-reference-math-divide.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

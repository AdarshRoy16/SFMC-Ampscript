# Subtract

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Calculate a balance after applying credit.

## Syntax

```ampscript
Subtract(minuend, subtrahend)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `minuend` | number | Required | Starting number before subtraction. |
| `subtrahend` | number | Required | Number subtracted from the starting number. |

## Return value

Number; 85 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Subtract(120, 35)=%%
```

## Context and restrictions

Server-side expression evaluation in Engagement messages and pages; input must have a compatible numeric representation.

## Edge cases and common errors

Operand order matters. Negative results are possible; enforce business rules separately.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-math/mc-ampscript-reference-math-subtract.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

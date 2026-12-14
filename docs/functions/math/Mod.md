# Mod

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Determine how many items remain after forming full packs.

## Syntax

```ampscript
Mod(dividend, divisor)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dividend` | number | Required | Number being divided. |
| `divisor` | number | Required | Nonzero number to divide by. |

## Return value

Numeric remainder; 5 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Mod(29, 6)=%%
```

## Context and restrictions

Server-side expression evaluation in Engagement messages and pages; input must have a compatible numeric representation.

## Edge cases and common errors

A zero divisor is invalid. Test negative or decimal operands against your intended business rules.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-math/mc-ampscript-reference-math-mod.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

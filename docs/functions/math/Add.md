# Add

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Combine a basket subtotal and delivery charge.

## Syntax

```ampscript
Add(number1, number2)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `number1` | number | Required | Numeric operand; the two operands are added or multiplied. |
| `number2` | number | Required | Numeric operand; the two operands are added or multiplied. |

## Return value

Number; this example yields 90.5.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Add(84.5, 6)=%%
```

## Context and restrictions

Server-side expression evaluation in Engagement messages and pages; input must have a compatible numeric representation.

## Edge cases and common errors

Supply numeric inputs; locale-formatted prices are display strings, not reliable operands.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-math/mc-ampscript-reference-math-add.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

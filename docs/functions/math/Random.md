# Random

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Choose a variant number for a small content experiment.

## Syntax

```ampscript
Random(lowerBound, upperBound)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `lowerBound` | number | Required | Inclusive lower/upper integer bound for the random result. |
| `upperBound` | number | Required | Inclusive lower/upper integer bound for the random result. |

## Return value

Integer between the inclusive bounds; 1, 2, 3, or 4 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Random(1, 4)=%%
```

## Context and restrictions

Server-side expression evaluation in Engagement messages and pages; input must have a compatible numeric representation.

## Edge cases and common errors

Do not use this for secrets or stable assignments. Re-rendering can choose another value.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-random.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

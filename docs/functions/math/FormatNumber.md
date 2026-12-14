# FormatNumber

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Present a calculated ratio or amount with a numeric format.

## Syntax

```ampscript
FormatNumber(number, formatType, cultureCode)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `number` | string or number | Required | Numeric input; use a period decimal separator rather than a localized display string. |
| `formatType` | string | Required | Numeric format code with optional precision, for example N2 or P1. |
| `cultureCode` | string | Optional | Locale controlling display conventions, such as en_US; does not perform currency conversion. |

## Return value

Formatted text; 37.5% here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=FormatNumber(0.375, "P1", "en_US")=%%
```

## Context and restrictions

Server-side expression evaluation in Engagement messages and pages; input must have a compatible numeric representation.

## Edge cases and common errors

Use C, D, E, F, G, N, P, R, or X where valid for the input type; a precision suffix controls digits. A formatted result is not a calculation value.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-formatNumber.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

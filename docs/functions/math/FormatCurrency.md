# FormatCurrency

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Present an amount using a selected currency locale.

## Syntax

```ampscript
FormatCurrency(number, cultureCode, decimalPlaces, currencySymbol)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `number` | string or number | Required | Numeric input; use a period decimal separator rather than a localized display string. |
| `cultureCode` | string | Required | Locale controlling display conventions, such as en_US; does not perform currency conversion. |
| `decimalPlaces` | number | Optional | Displayed fractional digits; defaults to 2 for FormatCurrency. |
| `currencySymbol` | string | Optional | Explicit display-symbol override; supply decimalPlaces before this argument. |

## Return value

Formatted text; $2,499.50 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=FormatCurrency(2499.5, "en_US", 2, "$")=%%
```

## Context and restrictions

Server-side expression evaluation in Engagement messages and pages; input must have a compatible numeric representation.

## Edge cases and common errors

Default precision is 2. Input uses a decimal point; changing a symbol does not perform currency conversion.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-formatCurrency.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

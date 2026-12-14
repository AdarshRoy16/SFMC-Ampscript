# Format

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Apply an explicit display format to a number or date.

## Syntax

```ampscript
Format(input, outputFormat, dataFormat, cultureCode)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `input` | datetime, number, or string | Required | Date, number, or text value to format. |
| `outputFormat` | string | Required | Standard or custom display-format pattern for the chosen data type. |
| `dataFormat` | string | Optional | Date or Number; specify explicitly to avoid input-type inference. |
| `cultureCode` | string | Optional | Locale controlling display conventions, such as en_US; does not perform currency conversion. |

## Return value

Formatted text; 1,234.5 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Format(1234.5, "N1", "Number", "en_US")=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

Specify Number or Date to disambiguate the input. Formatting does not convert currencies or establish a timezone.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-format.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

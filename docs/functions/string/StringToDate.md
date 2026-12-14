# StringToDate

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Parse a predictable date before using date functions.

## Syntax

```ampscript
StringToDate(dateString)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dateString` | string | Required | Parseable date/timestamp string; ISO notation avoids regional ambiguity. |

## Return value

Engagement datetime; the example displays 2026.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @d
SET @d = StringToDate("2026-11-20")
Output(DatePart(@d, "Y"))
]%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

Prefer ISO input. Ordinal day suffixes, non-English month names, and ambiguous day-first numeric dates are unsupported. Next returns locale-formatted text instead of an Engagement datetime.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-string-to-date.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# DateDiff

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Measure the gap between two dates.

## Syntax

```ampscript
DateDiff(startDate, endDate, unitOfDifference)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `startDate` | date | Required | Beginning datetime for the difference calculation. |
| `endDate` | date | Required | Ending datetime; the calculation subtracts startDate from this value. |
| `unitOfDifference` | string | Required | Date unit/component: Y year, M month, D day, H hour, MI minute. |

## Return value

Numeric difference; 7 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=DateDiff("2026-11-20", "2026-11-27", "D")=%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

Units are Y, M, D, H, MI. Reversing dates changes the sign; align timezones and do not treat months as fixed day counts.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-date-diff.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

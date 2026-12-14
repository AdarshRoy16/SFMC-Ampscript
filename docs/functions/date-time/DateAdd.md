# DateAdd

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Calculate a reminder date from a known date.

## Syntax

```ampscript
DateAdd(date, amountToAdd, unitToAdd)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `date` | date | Required | Input date/datetime before adding the interval. |
| `amountToAdd` | number | Required | Signed numeric interval; a negative amount subtracts time. |
| `unitToAdd` | string | Required | Date unit/component: Y year, M month, D day, H hour, MI minute. |

## Return value

Datetime representing 27 November 2026; display format varies.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=DateAdd("2026-11-20", 7, "D")=%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

Units are Y, M, D, H, MI. Negative amounts subtract; test month-end transitions and parse input before arithmetic.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-date-add.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

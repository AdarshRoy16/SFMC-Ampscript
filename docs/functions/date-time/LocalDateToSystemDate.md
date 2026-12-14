# LocalDateToSystemDate

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Convert a Business Unit local timestamp for system-time comparison.

## Syntax

```ampscript
LocalDateToSystemDate(timeToConvert)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `timeToConvert` | string | Required | Timestamp expressed in the BU local timezone. |

## Return value

Datetime converted from BU local time to system time.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=LocalDateToSystemDate("2026-11-20 10:00:00")=%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

Output depends on BU timezone configuration. This does not accept an arbitrary source timezone argument.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-local-date-to-system-date.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

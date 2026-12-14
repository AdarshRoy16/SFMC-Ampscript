# SystemDateToLocalDate

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Display a system timestamp in the Business Unit timezone.

## Syntax

```ampscript
SystemDateToLocalDate(systemTime)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `systemTime` | string | Required | Timestamp expressed in Engagement system time (CST without daylight saving). |

## Return value

Datetime expressed in BU local time.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=SystemDateToLocalDate(Now())=%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

BU local time is not necessarily the recipient’s timezone. Avoid applying this conversion twice.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-system-date-to-local-date.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

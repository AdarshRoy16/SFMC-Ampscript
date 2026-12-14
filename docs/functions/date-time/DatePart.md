# DatePart

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Extract one component for a date-based rule.

## Syntax

```ampscript
DatePart(dateString, datePart)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dateString` | string | Required | Parseable date/timestamp string; ISO notation avoids regional ambiguity. |
| `datePart` | string | Required | Date unit/component: Y year, M month, D day, H hour, MI minute. |

## Return value

Numeric date component; 11 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=DatePart("2026-11-20", "M")=%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

Use Y, M, D, H, or MI. M means month and MI means minute; the function does not perform timezone conversion.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-date-part.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# Now

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Capture the runtime clock or preserve the original send timestamp.

## Syntax

```ampscript
Now(boolPreserveEmailSentTime)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `boolPreserveEmailSentTime` | boolean | Optional | true preserves subscriber send time where applicable; false (default) uses current time. CloudPages ignores the flag. |

## Return value

System datetime. With false/default, current time; with true, job start time for list/DE/manual sends and definition publish time for triggered/journey sends.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @renderedAt
SET @renderedAt = Now()
Output(v(@renderedAt))
]%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

CloudPages always returns current time regardless of the flag. The official introductory prose and flag description conflict with its context matrix; this entry follows that matrix. Engagement system time is CST without DST.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-now.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

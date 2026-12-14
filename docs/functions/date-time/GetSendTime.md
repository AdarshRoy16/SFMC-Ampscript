# GetSendTime

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read send timing rather than a later web rendering time.

## Syntax

```ampscript
GetSendTime(boolAllSubscribers)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `boolAllSubscribers` | boolean | Optional | true requests job start/publish time; false (default) requests subscriber completion time, subject to rendering context. |

## Return value

System datetime; true selects job start/publish time.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=GetSendTime(true)=%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

Default false selects individual subscriber completion. true selects job start for list/DE/manual sends or publish time for triggered/journey sends. Web-view/HTTP contexts use job start/publish time regardless of the flag. System time is CST without DST.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-get-send-time.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

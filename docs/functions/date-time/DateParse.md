# DateParse

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Interpret a timestamp with an explicit UTC preference.

## Syntax

```ampscript
DateParse(dateString, boolUseUtc)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dateString` | string | Required | Parseable date/timestamp string; ISO notation avoids regional ambiguity. |
| `boolUseUtc` | boolean | Optional | true requests UTC; false (default) uses the Business Unit local setting. |

## Return value

Engagement datetime; the example displays 2026.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @parsed
SET @parsed = DateParse("2026-11-20T10:30:00Z", true)
Output(DatePart(@parsed, "Y"))
]%%
```

## Context and restrictions

Server-side Engagement date processing. System time is CST (UTC−06:00) without daylight saving; BU-local time depends on account configuration.

## Edge cases and common errors

boolUseUtc defaults to false (BU local). Prefer ISO input; unsupported date forms match StringToDate restrictions. Next returns locale-formatted text, so do not assume datetime chaining there.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-date-time/mc-ampscript-reference-date-time-date-parse.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

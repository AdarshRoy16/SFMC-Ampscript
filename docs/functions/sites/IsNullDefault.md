# IsNullDefault

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Provide a fallback when a Smart Capture field is null.

## Syntax

```ampscript
IsNullDefault(nonNullValue, nullValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `nonNullValue` | string | Required | Candidate Smart Capture value returned when it is not null. |
| `nullValue` | string | Required | Fallback returned when the candidate is null. |

## Return value

First value when non-null; otherwise the second value.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=IsNullDefault(RequestParameter("deliveryNote"), "No delivery note")=%%
```

## Context and restrictions

Smart Capture form processing; validate and encode submitted text before storing or rendering it.

## Edge cases and common errors

Designed for Smart Capture defaults. Do not assume an empty string equals null; use Empty with IF when both should trigger a fallback.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sites/mc-ampscript-reference-sites-is-null-default.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

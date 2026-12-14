# WAT

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Resolve a configured Web Analytics Connector parameter set.

## Syntax

```ampscript
WAT(parameterSetKey, parameterValue1, [parameterValue2, ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `parameterSetKey` | string | Required | Support-configured Web Analytics Connector parameter-set external key. |
| `parameterValue1` | string | Required | Substitution value for WAT; query-parameter value for a page URL. Additional values/pairs follow in order. |

## Return value

Tracking parameter text from the configured set.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=WAT("delivery-campaign", "autumn", "collection")=%%
```

## Context and restrictions

Web Analytics Connector configuration used by email tracking; not a general URL encoder.

## Edge cases and common errors

Use constants/numbers for job-level resolution, not variables or function calls. Support must configure the parameter-set external key. WATP positions map to these values.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-wat.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

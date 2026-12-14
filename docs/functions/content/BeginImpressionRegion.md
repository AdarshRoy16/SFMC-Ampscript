# BeginImpressionRegion

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Start tracking a particular offer region.

## Syntax

```ampscript
BeginImpressionRegion(regionName)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `regionName` | string | Required | Impression-tracking region name; tracking is supported in outbound messages. |

## Return value

No rendered result; starts an impression region.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[ BeginImpressionRegion("DeliveryOffer") ]%%
<p>Collect your order this weekend.</p>
%%[ EndImpressionRegion() ]%%
```

## Context and restrictions

Outbound messages only; CloudPages does not support impression regions.

## Edge cases and common errors

Pair with EndImpressionRegion; use stable region names for useful reporting.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-begin-impression-region.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

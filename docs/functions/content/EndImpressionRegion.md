# EndImpressionRegion

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Close a previously opened tracking region.

## Syntax

```ampscript
EndImpressionRegion(boolEndAllRegions)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `boolEndAllRegions` | boolean | Optional | true closes all open regions; false (default) closes the most recent region. |

## Return value

No rendered result; closes one region or all open regions.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[ BeginImpressionRegion("CollectionOffer") ]%%
<p>Collection is available.</p>
%%[ EndImpressionRegion(false) ]%%
```

## Context and restrictions

Outbound messages only; unsupported on CloudPages.

## Edge cases and common errors

Default false closes the most recent region; true closes all. Unbalanced regions make attribution difficult.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-end-impression-region.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

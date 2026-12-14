# GetPortfolioItem

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read the contents of a Classic Portfolio file.

## Syntax

```ampscript
GetPortfolioItem(itemExternalKey)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `itemExternalKey` | string | Required | Classic Portfolio item external key. |

## Return value

File contents as text; not the asset URL.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=GetPortfolioItem("legacy-size-guide")=%%
```

## Context and restrictions

Classic Portfolio; verify the asset exists and is accessible in the executing BU.

## Edge cases and common errors

The argument is an external key, not an asset ID. A Content Builder asset is a different repository.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-get-portfolio-item.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# ExecuteFilter

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Run a saved data-extension filter for a web product listing.

## Syntax

```ampscript
ExecuteFilter(dataFilterExternalId)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataFilterExternalId` | string | Required | External key of a saved filter based on a DE, not a profile-attribute filter. |

## Return value

Rowset; unordered.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = ExecuteFilter("demo-instock-filter")
Output(RowCount(@rows))
]%%
```

## Context and restrictions

CloudPages, landing pages, microsites, and MobileConnect SMS; not email.

## Edge cases and common errors

Create the saved filter and use its external key. Profile-attribute filters are unsupported. An empty result must be checked before Row access.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-execute-filter.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

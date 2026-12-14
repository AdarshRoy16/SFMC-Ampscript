# ExecuteFilterOrderedRows

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Run a saved data-extension filter for a web product listing.

## Syntax

```ampscript
ExecuteFilterOrderedRows(dataFilterExternalId, numRows, sortColumn)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataFilterExternalId` | string | Required | External key of a saved filter based on a DE, not a profile-attribute filter. |
| `numRows` | number | Required | Requested result count. See the function’s limit and special zero behavior below. |
| `sortColumn` | string | Required | Column plus ASC/DESC; lookup functions also allow comma-separated sort clauses. |

## Return value

Rowset; sorted as requested.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = ExecuteFilterOrderedRows("demo-instock-filter", 5, "Price ASC")
Output(RowCount(@rows))
]%%
```

## Context and restrictions

CloudPages, landing pages, microsites, and MobileConnect SMS; not email.

## Edge cases and common errors

Create the saved filter and use its external key. Profile-attribute filters are unsupported. numRows 0 requests all results; Salesforce documents no maximum, so bound requests for page performance.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-execute-filter-ordered-rows.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

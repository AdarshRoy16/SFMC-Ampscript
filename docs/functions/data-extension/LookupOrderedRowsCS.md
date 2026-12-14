# LookupOrderedRowsCS

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Retrieve sorted matching products.

## Syntax

```ampscript
LookupOrderedRowsCS(dataExt, numRows, sortColumn, searchColumn1, searchValue1, [searchColumn2, searchValue2 ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExt` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |
| `numRows` | number | Required | Requested result count. See the function’s limit and special zero behavior below. |
| `sortColumn` | string | Required | Column plus ASC/DESC; lookup functions also allow comma-separated sort clauses. |
| `searchColumn1` | string | Required | Name of a matching column; append a value for each search column. |
| `searchValue1` | string | Required | Match value for the corresponding search column; multiple pairs narrow the match. |

## Return value

Rowset; empty when no match.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = LookupOrderedRowsCS("DemoProducts", 5, "Price ASC, SKU ASC", "Category", "Stationery")
IF RowCount(@rows) > 0 THEN
 Output(Field(Row(@rows, 1), "Name"))
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Engagement DE processing. See the setup guide and use the email/web write variant appropriate to your channel.

## Edge cases and common errors

Case-sensitive matching. Maximum 2,000 rows; numRows below 1 requests all matches within that ceiling. Add a unique secondary sort to resolve ties. Additional filter pairs are combined with AND.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-lookup-ordered-rows-cs.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# Row

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Select one row before reading its fields.

## Syntax

```ampscript
Row(rowset, rowPosition)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `rowset` | string | Required | Rowset returned by a lookup, filter, parser, or API retrieve. |
| `rowPosition` | string | Required | 1-based row position; must be within RowCount(rowset). |

## Return value

Row object; the example displays Paper.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows, @row
SET @rows = BuildRowSetFromString("Pen|Paper", "|")
SET @row = Row(@rows, 2)
Output(Field(@row, 1))
]%%
```

## Context and restrictions

Marketing Cloud Engagement DE processing. See the setup guide and use the email/web write variant appropriate to your channel.

## Edge cases and common errors

Row positions start at 1. Check RowCount before accessing a row; zero and positions beyond the rowset are invalid.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-row.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

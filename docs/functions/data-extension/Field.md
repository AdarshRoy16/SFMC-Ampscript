# Field

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read a field from a row with explicit missing-field behavior.

## Syntax

```ampscript
Field(row, fieldName, boolExceptionIfNotFound)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `row` | row object | Required | Row object returned by Row or ClaimRow. |
| `fieldName` | string | Required | Field name to read/write; Field also accepts ordinal 1 for an unnamed string-rowset column. |
| `boolExceptionIfNotFound` | boolean | Optional | true (default) raises for missing field; false returns empty text. |

## Return value

Field value; Pen here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = BuildRowSetFromString("Pen|Paper", "|")
Output(Field(Row(@rows, 1), 1, false))
]%%
```

## Context and restrictions

Marketing Cloud Engagement DE processing. See the setup guide and use the email/web write variant appropriate to your channel.

## Edge cases and common errors

Default true raises on a missing field; false returns empty text. This flag does not make an invalid Row position safe. Unnamed string-rowset columns use ordinal 1.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-field.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

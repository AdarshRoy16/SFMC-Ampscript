# UpdateData

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Change a preference on matching existing rows.

## Syntax

```ampscript
UpdateData(dataExt, columnValuePairs, searchColumnName1, searchValue1, [searchColumnName2, searchValue2,] columnToUpdate1, updatedValue1, [columnToUpdate2, updateValue2])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExt` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |
| `columnValuePairs` | number | Required | Number of search column/value pairs; not the number of fields being written. |
| `searchColumnName1` | string | Required | Name of a matching column; append a value for each search column. |
| `searchValue1` | string | Required | Match value for the corresponding search column; multiple pairs narrow the match. |
| `columnToUpdate1` | string | Required | Destination column to write; additional destination/value pairs may follow. |
| `updatedValue1` | string | Required | Value written to the corresponding destination column. |

## Return value

Number of affected rows.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @affected
SET @affected = UpdateData("DemoPreferences", 1, "SubscriberKey", "demo-204", "Channel", "Email")
Output(v(@affected))
]%%
```

## Context and restrictions

CloudPages, landing pages, microsites, and SMS; use the DE variant for email.

## Edge cases and common errors

The count is the number of search pairs, not the number of updated fields. Keep all name/value pairs balanced. Validate types and required fields; a missing match does not insert a record. Salesforce also documents partial updates when search-pair and update-pair counts differ; align the groups when writing multiple fields. Bad counts/column names can raise; missing matches or incompatible value types prevent updates.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-update-data.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

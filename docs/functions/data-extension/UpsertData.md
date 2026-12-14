# UpsertData

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Insert a preference when absent, or update an existing match.

## Syntax

```ampscript
UpsertData(dataExt, columnValuePairs, searchColumnName1, searchValue1, [searchColumnName2, searchValue2,] columnToUpsert1, upsertedValue1, [columnToUpsert2, upsertedValue2])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExt` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |
| `columnValuePairs` | number | Required | Number of search column/value pairs; not the number of fields being written. |
| `searchColumnName1` | string | Required | Name of a matching column; append a value for each search column. |
| `searchValue1` | string | Required | Match value for the corresponding search column; multiple pairs narrow the match. |
| `columnToUpsert1` | string | Required | Destination column to write; additional destination/value pairs may follow. |
| `upsertedValue1` | string | Required | Value written to the corresponding destination column. |

## Return value

Number of affected rows.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @affected
SET @affected = UpsertData("DemoPreferences", 1, "SubscriberKey", "demo-204", "Channel", "Email")
Output(v(@affected))
]%%
```

## Context and restrictions

CloudPages, landing pages, microsites, and SMS; use the DE variant for email.

## Edge cases and common errors

The count is the number of search pairs, not the number of updated fields. Keep all name/value pairs balanced. Validate types and required fields; use a unique key to avoid unintended multi-row updates. Salesforce documents partial writes when search-pair and upsert-pair counts differ; provide one search pair per field being upserted. A bad column/count raises; a type mismatch can prevent writes. Keep the sample at one search/one write pair.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-upsert-data.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

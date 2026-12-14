# InsertData

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Insert a new demonstration preference record.

## Syntax

```ampscript
InsertData(dataExt, columnName1, valueToInsert1, [columnName2, valueToInsert2 ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExt` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |
| `columnName1` | string | Required | DE column used for insertion or deletion matching, according to the function. |
| `valueToInsert1` | string | Required | Value inserted into the corresponding DE column; further pairs may follow. |

## Return value

Number of inserted rows.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @inserted
SET @inserted = InsertData("DemoPreferences", "SubscriberKey", "demo-204", "Channel", "Email")
Output(v(@inserted))
]%%
```

## Context and restrictions

CloudPages, landing pages, microsites, and SMS; use InsertDE in email.

## Edge cases and common errors

Repeat column/value pairs. Supply all required fields and respect data types and lengths. A duplicate primary key can fail; use upsert when repeats are expected.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-insert-data.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

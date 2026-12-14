# DeleteData

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Delete matching demonstration records.

## Syntax

```ampscript
DeleteData(dataExt, columnName1, valueToDelete1, [columnName2, valueToDelete2 ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExt` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |
| `columnName1` | string | Required | DE column used for insertion or deletion matching, according to the function. |
| `valueToDelete1` | string | Required | Value to match in the corresponding delete-filter column. |

## Return value

Number of deleted rows.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @deleted
SET @deleted = DeleteData("DemoPreferences", "SubscriberKey", "demo-204")
Output(v(@deleted))
]%%
```

## Context and restrictions

CloudPages, landing pages, microsites, and SMS; use DeleteDE in email.

## Edge cases and common errors

Additional column/value pairs narrow the match. A non-unique filter can delete multiple rows; use a unique key. Deletion is permanent in the DE.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-delete-data.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

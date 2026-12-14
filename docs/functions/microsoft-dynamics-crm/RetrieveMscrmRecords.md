# RetrieveMscrmRecords

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read accounts matching an explicit Dynamics condition.

## Syntax

```ampscript
RetrieveMscrmRecords(entityName, fieldsToRetrieve, queryFieldName, queryFieldOperator, queryFieldValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `entityName` | string | Required | Dynamics logical entity name, such as account or contact. |
| `fieldsToRetrieve` | string | Required | Comma-separated API/logical field names to include in returned records. |
| `queryFieldName` | string | Required | Field name used by a retrieval condition. |
| `queryFieldOperator` | string | Required | Comparison operator supported by the connector, for example =. |
| `queryFieldValue` | string | Required | Match value for the retrieval condition; additional Salesforce condition triples are ANDed. |

## Return value

Rowset of requested record fields.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @accounts
SET @accounts = RetrieveMscrmRecords("account", "accountid,name", "address1_city", "=", "Bristol")
Output(RowCount(@accounts))
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

Use logical field names and an operator supported by the connector. Check RowCount before Row; do not assume result order or unlimited retrieval.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-retrieve-records.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# UpsertMscrmRecord

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Find the newest matching account, updating it or creating it when absent.

## Syntax

```ampscript
UpsertMscrmRecord(entityName, sortField, sortType, numPairsForFilter, filterAttributeName, filterAttributeValue, numPairsForUpdate, updateAttributeName, updateAttributeValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `entityName` | string | Required | Dynamics logical entity name, such as account or contact. |
| `sortField` | string | Required | Dynamics logical field used to choose among matching records. |
| `sortType` | string | Required | ASC or DESC ordering for record selection. |
| `numPairsForFilter` | number | Required | Number of attribute/value pairs in the filter group. |
| `filterAttributeName` | string | Required | Filter attribute name or its matching value, respectively; repeat as pairs. |
| `filterAttributeValue` | string | Required | Filter attribute name or its matching value, respectively; repeat as pairs. |
| `numPairsForUpdate` | number | Required | Number of attribute/value pairs in the update group. |
| `updateAttributeName` | string | Required | Destination attribute name or its new value, respectively; repeat as pairs. |
| `updateAttributeValue` | string | Required | Destination attribute name or its new value, respectively; repeat as pairs. |

## Return value

GUID string of the updated or newly created record.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @id
IF _messagecontext == "SEND" THEN
 SET @id = UpsertMscrmRecord("account", "createdon", "DESC", 1, "name", "Demo Delivery", 1, "address1_city", "Bristol")
ENDIF
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

Filter/update pair counts must match their groups. Multiple matches select one after sorting; a non-unique filter can change the wrong account. Salesforce names the filter count inconsistently in syntax and prose.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-upsert-record.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

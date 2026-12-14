# UpdateMscrmRecords

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Apply one field change to an explicit set of test Dynamics records.

## Syntax

```ampscript
UpdateMscrmRecords(entityName, guidsToUpdate, attributeName1, attributeValue1, [attributeName2, attributeValue2] ... )
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `entityName` | string | Required | Dynamics logical entity name, such as account or contact. |
| `guidsToUpdate` | string | Required | Comma-separated Dynamics record GUIDs to update. |
| `attributeName1` | string | Required | Dynamics logical attribute name to populate; repeat with its value for additional fields. |
| `attributeValue1` | string | Required | Value for the corresponding Dynamics attribute. |

## Return value

Number of successfully updated records.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @updated
IF _messagecontext == "SEND" THEN
 SET @updated = UpdateMscrmRecords("account", "11111111-1111-4111-8111-111111111111", "address1_city", "Bristol")
ENDIF
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

The GUID list can contain comma-separated IDs. Additional attribute/value pairs apply to those records; invalid IDs, types, or permissions can prevent updates.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-update-records.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

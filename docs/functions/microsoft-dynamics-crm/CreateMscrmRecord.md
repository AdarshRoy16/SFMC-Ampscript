# CreateMscrmRecord

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Create a test account in the connected Dynamics organization.

## Syntax

```ampscript
CreateMscrmRecord(entityName, numFields, attributeName1, attributeValue1, [attributeName2, attributeValue2] ...)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `entityName` | string | Required | Dynamics logical entity name, such as account or contact. |
| `numFields` | number | Required | Count of field/attribute name-value pairs that follow; must match the supplied pairs. |
| `attributeName1` | string | Required | Dynamics logical attribute name to populate; repeat with its value for additional fields. |
| `attributeValue1` | string | Required | Value for the corresponding Dynamics attribute. |

## Return value

GUID string of the created record.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @id
IF _messagecontext == "SEND" THEN
 SET @id = CreateMscrmRecord("account", 2, "name", "Demo Delivery", "address1_city", "Bristol")
ENDIF
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

numFields must match supplied pairs. Use logical entity/attribute names; required attributes and CRM validation still apply. Repeated rendering can create duplicates.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-create-record.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# CreateSalesforceObject

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Create a test case through Marketing Cloud Connect.

## Syntax

```ampscript
CreateSalesforceObject(objectName, numFields, fieldName1, fieldValue1, [fieldName2, fieldValue2] ... )
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `objectName` | string | Required | SOAP type or Salesforce object API name, as appropriate to this function. |
| `numFields` | number | Required | Count of field/attribute name-value pairs that follow; must match the supplied pairs. |
| `fieldName1` | string | Required | Salesforce field API name; append its value and any further field/value pairs. |
| `fieldValue1` | string | Required | Value for the associated Salesforce field. |

## Return value

ID string for the newly created CRM record.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @caseId
IF _messagecontext == "SEND" THEN
 SET @caseId = CreateSalesforceObject("Case", 2, "Subject", "Delivery question A-204", "Origin", "Email")
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Connect to Sales/Service Cloud is required. Minimize per-subscriber CRM calls in large sends.

## Edge cases and common errors

The field count must equal the supplied pairs. Required fields, validation rules, permissions, and duplicate rules still apply. A repeated render can create another record; use an application-level unique reference.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-salesforce/mc-ampscript-reference-salesforce-create-object.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

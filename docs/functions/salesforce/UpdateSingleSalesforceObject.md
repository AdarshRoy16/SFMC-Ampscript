# UpdateSingleSalesforceObject

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Update one field on a known test CRM record.

## Syntax

```ampscript
UpdateSingleSalesforceObject(objectName, idToUpdate, fieldName, fieldValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `objectName` | string | Required | SOAP type or Salesforce object API name, as appropriate to this function. |
| `idToUpdate` | string | Required | Salesforce record ID to update; confirm object and access permissions. |
| `fieldName` | string | Required | Field name to read/write; Field also accepts ordinal 1 for an unnamed string-rowset column. |
| `fieldValue` | string | Required | Value for the associated Salesforce field. |

## Return value

1 for a successful update; 0 otherwise.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @ok
IF _messagecontext == "SEND" THEN
 SET @ok = UpdateSingleSalesforceObject("Contact", "003000000000AAA", "Department", "Demo Delivery")
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Connect required; avoid high-volume synchronous CRM writes during sends.

## Edge cases and common errors

Replace the illustrative ID with a permitted test record. Preview renders can update live CRM data unless guarded. Validation rules and field permissions still apply.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-salesforce/mc-ampscript-reference-salesforce-update-single-object.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

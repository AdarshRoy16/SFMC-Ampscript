# InvokeExecute

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Execute a configured SOAP action and inspect per-item results.

## Syntax

```ampscript
InvokeExecute(apiObject, statusMessage, requestId)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `apiObject` | API Object | Required | Constructed SOAP object to operate on; use the schema for the selected method. |
| `statusMessage` | AMPscript variable | Output variable; pass a variable when used | Output variable receiving the operation-level status message. |
| `requestId` | AMPscript variable | Output variable; pass a variable when used | Output variable receiving the SOAP request correlation ID. |

## Return value

Result rowset with per-item fields; overall status and request ID use output variables.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @request, @property, @rows, @status, @requestId
IF _messagecontext == "SEND" THEN
 SET @request = CreateObject("ExecuteRequest")
 SetObjectProperty(@request, "Name", "LogUnsubEvent")
 SET @property = CreateObject("APIProperty")
 SetObjectProperty(@property, "Name", "SubscriberKey")
 SetObjectProperty(@property, "Value", "demo-204")
 AddObjectArrayItem(@request, "Parameters", @property)
 SET @rows = InvokeExecute(@request, @status, @requestId)
 IF RowCount(@rows) > 0 THEN
  SET @status = Field(Row(@rows, 1), "StatusMessage")
 ENDIF
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Engagement SOAP API objects and permissions; RaiseError has separate send semantics. Constructed objects are not persistent records until invoked.

## Edge cases and common errors

This test operation can unsubscribe the test subscriber. Production unsubscribe attribution also needs appropriate send identifiers. Salesforce prose calls the return a status code, but its example accesses it with Row/Field; follow the demonstrated rowset shape.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-api/mc-ampscript-reference-api-invoke-execute.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

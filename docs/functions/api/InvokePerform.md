# InvokePerform

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Run a SOAP Perform action on an identified object.

## Syntax

```ampscript
InvokePerform(apiObject, actionToPerform, statusMessage)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `apiObject` | API Object | Required | Constructed SOAP object to operate on; use the schema for the selected method. |
| `actionToPerform` | string | Required | SOAP action supported by the chosen object, such as start or stop. |
| `statusMessage` | AMPscript variable | Output variable; pass a variable when used | Output variable receiving the operation-level status message. |

## Return value

SOAP status string with a status-message output variable.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @definition, @status, @message
IF _messagecontext == "SEND" THEN
 SET @definition = CreateObject("TriggeredSendDefinition")
 SetObjectProperty(@definition, "CustomerKey", "demo-trigger-definition")
 SET @status = InvokePerform(@definition, "start", @message)
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Engagement SOAP API objects and permissions; RaiseError has separate send semantics. Constructed objects are not persistent records until invoked.

## Edge cases and common errors

Provision the test definition first. Allowed actions are object-specific; this example starts a definition and can change account behavior.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-api/mc-ampscript-reference-api-invoke-perform.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# InvokeCreate

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Persist a newly constructed Subscriber object.

## Syntax

```ampscript
InvokeCreate(apiObject, statusMessage, errorCode, createOptionsObject)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `apiObject` | API Object | Required | Constructed SOAP object to operate on; use the schema for the selected method. |
| `statusMessage` | AMPscript variable | Output variable (required) | Output variable receiving the operation-level status message. |
| `errorCode` | AMPscript variable | Output variable (required) | Output variable receiving the API error code. |
| `createOptionsObject` | API Object | Optional | Optional operation-specific SOAP options object. |

## Return value

SOAP operation status string, with message and error output variables.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @subscriber, @status, @message, @error
IF _messagecontext == "SEND" THEN
 SET @subscriber = CreateObject("Subscriber")
 SetObjectProperty(@subscriber, "SubscriberKey", "demo-204")
 SetObjectProperty(@subscriber, "EmailAddress", "demo204@example.org")
 SET @status = InvokeCreate(@subscriber, @message, @error)
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Engagement SOAP API objects and permissions; RaiseError has separate send semantics. Constructed objects are not persistent records until invoked.

## Edge cases and common errors

Examples modify All Subscribers in the executing account; use a dedicated test record. Check status and error outputs. Object permissions and operation-specific options affect results; create a fresh object for each Invoke call.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-api/mc-ampscript-reference-api-invoke-create.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

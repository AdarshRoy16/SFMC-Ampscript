# InvokeRetrieve

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read a small set of Subscriber properties through SOAP.

## Syntax

```ampscript
InvokeRetrieve(apiObject, statusMessage, requestId)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `apiObject` | API Object | Required | Constructed SOAP object to operate on; use the schema for the selected method. |
| `statusMessage` | AMPscript variable | Output variable; pass a variable when used | Output variable receiving the operation-level status message. |
| `requestId` | AMPscript variable | Output variable; pass a variable when used | Output variable receiving the SOAP request correlation ID. |

## Return value

Result rowset, plus operation status and request ID in output variables.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @request, @filter, @rows, @status, @requestId
SET @request = CreateObject("RetrieveRequest")
SetObjectProperty(@request, "ObjectType", "Subscriber")
AddObjectArrayItem(@request, "Properties", "SubscriberKey")
SET @filter = CreateObject("SimpleFilterPart")
SetObjectProperty(@filter, "Property", "SubscriberKey")
SetObjectProperty(@filter, "SimpleOperator", "equals")
AddObjectArrayItem(@filter, "Value", "demo-204")
SetObjectProperty(@request, "Filter", @filter)
SET @rows = InvokeRetrieve(@request, @status, @requestId)
Output(RowCount(@rows))
]%%
```

## Context and restrictions

Marketing Cloud Engagement SOAP API objects and permissions; RaiseError has separate send semantics. Constructed objects are not persistent records until invoked.

## Edge cases and common errors

Check the status before using results. Supported properties/filters depend on the SOAP ObjectType; this is not unlimited pagination or a DE Lookup replacement.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-api/mc-ampscript-reference-api-invoke-retrieve.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

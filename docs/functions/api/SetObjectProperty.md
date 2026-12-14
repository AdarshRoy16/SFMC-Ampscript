# SetObjectProperty

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Assign a property on a newly constructed API object.

## Syntax

```ampscript
SetObjectProperty(apiObject, propertyName, propertyValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `apiObject` | API Object | Required | Constructed SOAP object to operate on; use the schema for the selected method. |
| `propertyName` | string | Required | SOAP property name to assign. |
| `propertyValue` | string | Required | Value matching the SOAP property type; may itself be a constructed object. |

## Return value

Mutates the in-memory object; no useful scalar result.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @subscriber
SET @subscriber = CreateObject("Subscriber")
SetObjectProperty(@subscriber, "EmailAddress", "demo204@example.org")
]%%
```

## Context and restrictions

Marketing Cloud Engagement SOAP API objects and permissions; RaiseError has separate send semantics. Constructed objects are not persistent records until invoked.

## Edge cases and common errors

Property names and value types must match the SOAP schema. Setting a property does not persist it until an Invoke operation succeeds.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-api/mc-ampscript-reference-api-set-object-property.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

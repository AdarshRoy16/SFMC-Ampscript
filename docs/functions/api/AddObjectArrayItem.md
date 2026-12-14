# AddObjectArrayItem

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Add a nested attribute to a Subscriber object.

## Syntax

```ampscript
AddObjectArrayItem(apiObject, arrayProperty, itemToAdd)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `apiObject` | API Object | Required | Constructed SOAP object to operate on; use the schema for the selected method. |
| `arrayProperty` | string | Required | SOAP array-property name on the parent object. |
| `itemToAdd` | string | Required | Array element; supply an object or scalar according to the SOAP schema. |

## Return value

Mutates the object’s array; no useful scalar result.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @subscriber, @attribute
SET @subscriber = CreateObject("Subscriber")
SET @attribute = CreateObject("Attribute")
SetObjectProperty(@attribute, "Name", "DeliveryZone")
SetObjectProperty(@attribute, "Value", "North")
AddObjectArrayItem(@subscriber, "Attributes", @attribute)
]%%
```

## Context and restrictions

Marketing Cloud Engagement SOAP API objects and permissions; RaiseError has separate send semantics. Constructed objects are not persistent records until invoked.

## Edge cases and common errors

The property must be an array in the SOAP schema. Pass a constructed nested object when the array expects objects; the reference’s generic string type is not a universal requirement.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-api/mc-ampscript-reference-api-add-object-array.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

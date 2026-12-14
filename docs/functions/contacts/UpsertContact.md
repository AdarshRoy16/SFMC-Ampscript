# UpsertContact

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Set a MobileConnect attribute by phone number.

## Syntax

```ampscript
UpsertContact(channel, attribute, phoneNumber, keyToUpsert1, valueToUpsert1, [keyToUpsert2, valueToUpsert2 ...] )
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `channel` | string | Required | Use mobile; no other channel is supported by this function. |
| `attribute` | string | Required | Attribute name to read; for UpsertContact this must be phone. |
| `phoneNumber` | number | Required | Phone string; include country code for UpsertContact. IsPhoneNumber checks NANP formatting. |
| `keyToUpsert1` | string | Optional | MobileConnect attribute name; append more name/value pairs if needed. |
| `valueToUpsert1` | string | Optional | Value for the corresponding MobileConnect attribute. |

## Return value

Numeric result; 0 indicates successful processing in Salesforce’s example.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @result
SET @result = UpsertContact("mobile", "phone", "14155550128", "_City", "Bristol")
]%%
```

## Context and restrictions

MobileConnect contact data; requires the corresponding channel and attributes.

## Edge cases and common errors

Only mobile/phone matching is supported. Include country code and use attributes from the MobileConnect Data Attribute Group. Updating data does not establish messaging consent.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-contacts/mc-ampscript-reference-contacts-upsert-contact.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

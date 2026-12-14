# AddMscrmListMember

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Add a test contact to a Dynamics marketing list.

## Syntax

```ampscript
AddMscrmListMember(recordGuid, listGuid)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `recordGuid` | string | Required | Dynamics GUID of an existing record. |
| `listGuid` | string | Required | Dynamics GUID of the destination marketing list. |

## Return value

No return value.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
IF _messagecontext == "SEND" THEN
 AddMscrmListMember("11111111-1111-4111-8111-111111111111", "22222222-2222-4222-8222-222222222222")
ENDIF
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

Replace both illustrative GUIDs. Match the record type to the list’s member type; permissions and list state affect success.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-add-list-member.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

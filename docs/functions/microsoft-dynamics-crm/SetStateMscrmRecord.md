# SetStateMscrmRecord

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Change the state of a known test Dynamics account.

## Syntax

```ampscript
SetStateMscrmRecord(recordGuid, entityName, stateToSet, statusToSet)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `recordGuid` | string | Required | Dynamics GUID of an existing record. |
| `entityName` | string | Required | Dynamics logical entity name, such as account or contact. |
| `stateToSet` | string | Required | Dynamics state: active or inactive for supported entities. |
| `statusToSet` | string | Required | Documented status value: 0, 1, or -1 to choose the default. |

## Return value

No return value.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
IF _messagecontext == "SEND" THEN
 SetStateMscrmRecord("11111111-1111-4111-8111-111111111111", "account", "inactive", -1)
ENDIF
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

Use active/inactive and a valid status (0, 1, or -1 for default as documented). Some entities, including Opportunity, require special requests and cannot use this function.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-set-state-record.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

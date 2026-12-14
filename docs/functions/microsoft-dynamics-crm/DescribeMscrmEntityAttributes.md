# DescribeMscrmEntityAttributes

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Inspect fields available on a Dynamics entity.

## Syntax

```ampscript
DescribeMscrmEntityAttributes(entityName)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `entityName` | string | Required | Dynamics logical entity name, such as account or contact. |

## Return value

Metadata rowset including logical name, display name, type, and option metadata.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @attributes
SET @attributes = DescribeMscrmEntityAttributes("account")
Output(RowCount(@attributes))
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

Use a logical entity name. Boolean/state/status/picklist options include comma-delimited values; display labels are not necessarily values to write.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-describe-entity-attributes.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

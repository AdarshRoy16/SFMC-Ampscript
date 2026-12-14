# DescribeMscrmEntities

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Discover logical entity names before constructing a query.

## Syntax

```ampscript
DescribeMscrmEntities()
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

No parameters.

## Return value

Metadata rowset with logical and display names.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @entities
SET @entities = DescribeMscrmEntities()
Output(RowCount(@entities))
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

No parameters. Metadata visibility depends on integration permissions; use logical names in subsequent calls.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-describe-entities.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

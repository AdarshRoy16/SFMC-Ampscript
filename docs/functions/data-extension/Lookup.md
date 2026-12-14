# Lookup

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read one product attribute using a unique key.

## Syntax

```ampscript
Lookup(dataObject, returnColumn, searchColumn1, searchValue1, [searchColumn2, searchValue2...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataObject` | string | Required | DE name in Engagement; marketing-object API name in Next. |
| `returnColumn` | string | Required | Column whose value is returned. |
| `searchColumn1` | string | Required | Name of a matching column; append a value for each search column. |
| `searchValue1` | string | Required | Match value for the corresponding search column; multiple pairs narrow the match. |

## Return value

Scalar field value from the first matching record; empty when no match.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Lookup("DemoProducts", "Name", "SKU", "P-204")=%%
```

## Context and restrictions

Marketing Cloud Engagement DE processing. See the setup guide and use the email/web write variant appropriate to your channel.

## Edge cases and common errors

Use a unique key because duplicate matches have no useful ordering guarantee. Salesforce currently documents search column/value as case-sensitive; use the rowset family when explicit case behavior is needed.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-lookup.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

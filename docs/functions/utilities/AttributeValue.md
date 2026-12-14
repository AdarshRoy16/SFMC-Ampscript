# AttributeValue

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read personalization data with a missing-value fallback.

## Syntax

```ampscript
AttributeValue(attribute)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `attribute` | string | Required | Attribute name to read; for UpsertContact this must be phone. |

## Return value

Attribute value, or null when unavailable.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @tier
SET @tier = AttributeValue("RewardsTier")
IF Empty(@tier) THEN
 SET @tier = "Member"
ENDIF
Output(v(@tier))
]%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

The quoted argument is an attribute name. Available sources depend on subscriber and journey context; a standalone page may lack them.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-attribute-value.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

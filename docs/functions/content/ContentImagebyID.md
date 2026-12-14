# ContentImagebyID

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Render an image asset with a fallback.

## Syntax

```ampscript
ContentImageById(imageExternalId, defaultImageExternalId)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `imageExternalId` | string | Required | Content Builder Image asset ID, not an Image Block ID. |
| `defaultImageExternalId` | string | Fallback; supplied in example (official wording inconsistent) | Fallback Content Builder Image ID; the example supplies it to avoid ambiguity in official required/optional wording. |

## Return value

Complete img HTML element including the selected image URL.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=ContentImagebyID(204, 205)=%%
```

## Context and restrictions

Content Builder Image assets.

## Edge cases and common errors

Create both assets first. Do not put the result inside another img src attribute. Image Block assets are unsupported. Salesforce labels fallback required in the table but optional in usage; the example supplies it.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-image-by-id.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

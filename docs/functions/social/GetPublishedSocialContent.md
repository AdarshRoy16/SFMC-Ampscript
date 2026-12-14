# GetPublishedSocialContent

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Retrieve a published region for a Social Forward page.

## Syntax

```ampscript
GetPublishedSocialContent(regionId)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `regionId` | string | Required | Published Social Forward region identifier. |

## Return value

Published content string for the region ID.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=GetPublishedSocialContent("demo-delivery-region")=%%
```

## Context and restrictions

Landing pages or the Social Forward feature only; verify legacy feature provisioning.

## Edge cases and common errors

Create/publish the region first. This is a Social Forward region identifier, not an arbitrary Content Builder block key.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-social/mc-ampscript-reference-social-get-published-social-content.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

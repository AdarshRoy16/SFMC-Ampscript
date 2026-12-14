# CloudPagesURL

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Link from email to a page with encrypted parameters.

## Syntax

```ampscript
CloudPagesURL(pageId, [parameterName1, parameterValue1, ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `pageId` | number | Required | Published landing-page/Microsite numeric ID in the relevant page system. |
| `parameterName1` | string | Required | Custom query-parameter name; do not use platform-reserved names. |
| `parameterValue1` | string | Required | Substitution value for WAT; query-parameter value for a page URL. Additional values/pairs follow in order. |

## Return value

CloudPages URL containing an AES-GCM encrypted query string.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
<a href="%%=RedirectTo(CloudPagesURL(2048, "orderRef", "A-204"))=%%">View delivery</a>
```

## Context and restrictions

Email-to-CloudPages links. SMS/push use fails if the subscriber is absent from All Subscribers; test channel-specific behavior.

## Edge cases and common errors

Replace 2048 with a published page ID. Parameter pairs may repeat. Reserved names include PAGEID, MID, JID, LID, SID, JSB, and URLID. Encryption is not authorization; validate access to the referenced order.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sites/mc-ampscript-reference-sites-cloud-pages-url.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

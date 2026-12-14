# GetSocialPublishURL

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Build a Social Forward share link using a network code.

## Syntax

```ampscript
GetSocialPublishURL(socialNetworkCode, contentRegion, socialNetworkParamKey, socialNetworkParamValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `socialNetworkCode` | number/code | Required | Numeric network code from the official table, despite its generic string declaration. |
| `contentRegion` | string | Required | Published Social Forward region to share. |
| `socialNetworkParamKey` | string | Optional | Optional network-specific parameter name or value; repeat in pairs. |
| `socialNetworkParamValue` | string | Optional | Optional network-specific parameter name or value; repeat in pairs. |

## Return value

Share-link output for a configured content region.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
<a href="%%=GetSocialPublishURL(1, "demo-delivery-region")=%%">Share delivery offer</a>
```

## Context and restrictions

Marketing Cloud Engagement Social Forward; requires published shared content and supported network behavior.

## Edge cases and common errors

The first argument uses the numeric network code (1 is Facebook in the official table), despite the generic parameter type/name. Optional network parameter key/value pairs repeat. Several documented networks are obsolete; verify the destination.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-social/mc-ampscript-reference-social-get-social-publish-url.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

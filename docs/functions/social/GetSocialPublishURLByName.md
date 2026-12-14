# GetSocialPublishURLByName

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Build a Social Forward link using the network’s name and country.

## Syntax

```ampscript
GetSocialPublishURLByName(socialNetworkName, countryCode, contentRegion, socialNetworkParamKey, socialNetworkParamValue)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `socialNetworkName` | string | Required | Supported Social Forward network name, such as Facebook; verify service availability. |
| `countryCode` | string | Required | ISO country code, for example US. |
| `contentRegion` | string | Required | Published Social Forward region to share. |
| `socialNetworkParamKey` | string | Optional | Optional network-specific parameter name or value; repeat in pairs. |
| `socialNetworkParamValue` | string | Optional | Optional network-specific parameter name or value; repeat in pairs. |

## Return value

Share-link output for the named network and content region.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
<a href="%%=GetSocialPublishURLByName("Facebook", "US", "demo-delivery-region")=%%">Share delivery offer</a>
```

## Context and restrictions

Marketing Cloud Engagement Social Forward; verify legacy feature provisioning and destination behavior.

## Edge cases and common errors

Use a supported network name and ISO country code. Optional network key/value pairs repeat. Documentation includes defunct networks; existence in the table does not establish current service support.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-social/mc-ampscript-reference-social-get-social-publish-url-by-name.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

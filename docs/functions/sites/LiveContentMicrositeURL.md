# LiveContentMicrositeURL

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Link a text message to a hosted live coupon.

## Syntax

```ampscript
LiveContentMicrositeURL(contentType, externalKey)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `contentType` | string | Required | Only coupon is supported for live-content Microsite links. |
| `externalKey` | string | Required | External key of the published live coupon. |

## Return value

URL of a Microsite containing the live coupon.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=LiveContentMicrositeURL("coupon", "demo-weekend-coupon")=%%
```

## Context and restrictions

Legacy live-content Microsites, useful for SMS or plain-text email.

## Edge cases and common errors

Only coupon is accepted as contentType. Requires an existing live-content external key; a generic content block key is not interchangeable.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sites/mc-ampscript-reference-sites-live-content-microsite-url.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

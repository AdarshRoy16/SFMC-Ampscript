# MicrositeURL

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Link from a Classic email to a Classic Microsite.

## Syntax

```ampscript
MicrositeURL(pageId, parameterName1, parameterValue1, [parameterName2, parameterValue2] ... )
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `pageId` | number | Required | Published landing-page/Microsite numeric ID in the relevant page system. |
| `parameterName1` | string | Optional | Custom query-parameter name; do not use platform-reserved names. |
| `parameterValue1` | string | Optional | Substitution value for WAT; query-parameter value for a page URL. Additional values/pairs follow in order. |

## Return value

Microsite URL with encrypted query parameters.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
<a href="%%=RedirectTo(MicrositeURL(2048, "orderRef", "A-204"))=%%">Legacy delivery page</a>
```

## Context and restrictions

Classic Content email-to-Microsite links; use CloudPagesURL for modern CloudPages.

## Edge cases and common errors

Use a real Classic Microsite page ID. Avoid reserved PAGEID, MID, JID, LID, SID, JSB, URLID parameter names. Do not confuse Classic page IDs with CloudPages IDs.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sites/mc-ampscript-reference-sites-microsite-url.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

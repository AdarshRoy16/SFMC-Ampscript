# IsCHTMLBrowser

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Recognize a legacy compact-HTML user agent.

## Syntax

```ampscript
IsChtmlBrowser(userAgentHeader)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `userAgentHeader` | string | Required | User-agent string to test for legacy CHTML support. |

## Return value

Boolean browser classification.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=IsCHTMLBrowser("DoCoMo/2.0")=%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; request-dependent functions require a landing-page request.

## Edge cases and common errors

A user-agent test can be spoofed and does not establish full device capabilities. Test known agents in your target environment; this is a legacy browser check.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-is-chtml-browser.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

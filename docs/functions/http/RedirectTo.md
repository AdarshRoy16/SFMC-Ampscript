# RedirectTo

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Preserve email tracking for a dynamically assembled link.

## Syntax

```ampscript
RedirectTo(targetUrl)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `targetUrl` | string | Required | Trusted destination URL; behavior differs between email-link resolution and landing-page redirect. |

## Return value

Resolved URL for the tracked email link.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @destination
SET @destination = "https://example.org/orders/A-204"
]%%
<a href="%%=RedirectTo(@destination)=%%">View order</a>
```

## Context and restrictions

HTML email links; use Redirect for a landing-page HTTP redirect.

## Edge cases and common errors

Place inline in an HTML anchor href. It does not send a web-page redirect response. Allowlist destinations if any part comes from user input.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-redirect-to.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# Redirect

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Send a landing-page visitor to a fixed destination.

## Syntax

```ampscript
Redirect(redirectUrl)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `redirectUrl` | string | Required | Trusted destination URL; behavior differs between email-link resolution and landing-page redirect. |

## Return value

HTTP 302 response; browser navigates to the destination.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
Redirect("https://example.org/delivery-complete")
]%%
```

## Context and restrictions

Landing pages; use RedirectTo for dynamically tracked email anchor URLs.

## Edge cases and common errors

Use a trusted destination and call before emitting page content. Never redirect to an unchecked visitor-supplied URL.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sites/mc-ampscript-reference-sites-redirect.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# WrapLongURL

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Resolve a shorter form for an unwieldy image URL.

## Syntax

```ampscript
WrapLongURL(urlToShorten)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `urlToShorten` | string | Required | Long target URL for the platform shortening service. |

## Return value

Shortened URL for inputs longer than 975 characters; shorter URLs are returned unchanged. The generated link is environment-dependent.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @longUrl, @short
SET @longUrl = Concat("https://example.org/assets/banner.png?padding=", Char(97, 1000))
SET @short = WrapLongURL(@longUrl)
Output(v(@short))
]%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; request-dependent functions require a landing-page request.

## Edge cases and common errors

Targets the long-URL limitation in Outlook 2007–2013. Incompatible with Always On Clicks; an unavailable Member DB causes an error. This is not a general-purpose link-shortening guarantee.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-wrap-long-url.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

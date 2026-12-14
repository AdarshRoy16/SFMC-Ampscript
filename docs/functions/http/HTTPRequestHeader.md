# HTTPRequestHeader

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read a standard inbound request header on a landing page.

## Syntax

```ampscript
HttpRequestHeader(headerToRetrieve)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `headerToRetrieve` | string | Required | Standard inbound HTTP header name, for example User-Agent. |

## Return value

Header-value string.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @agent
SET @agent = HTTPRequestHeader("User-Agent")
]%%
```

## Context and restrictions

Landing-page HTTP requests; an email render has no equivalent visitor request.

## Edge cases and common errors

Only standard HTTP headers described by RFC 7231 are supported. Headers are client-controlled and cannot establish identity. Do not expect arbitrary custom-header access.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-request-header.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

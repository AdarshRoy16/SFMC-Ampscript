# URLEncode

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Encode an individual query value before constructing a URL.

## Syntax

```ampscript
URLEncode(urlToEncode, boolEncodeAllChars, boolEncodeAllStrings)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `urlToEncode` | string | Required | URL or component text to encode according to the two boolean flags. |
| `boolEncodeAllChars` | boolean | Optional | true encodes unsafe parameter characters; false (default) encodes only spaces as %20. |
| `boolEncodeAllStrings` | boolean | Optional | true permits encoding an arbitrary string; false (default) only encodes URL-parameter portions. |

## Return value

URL-safe text; the space is encoded.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Concat("https://example.org/search?q=", URLEncode("blue notebook", true, true))=%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; request-dependent functions require a landing-page request.

## Edge cases and common errors

Flags default to false. The second controls full parameter encoding versus spaces; the third allows encoding arbitrary strings. Encode components once; encoding a whole URL can alter separators.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-url-encode.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

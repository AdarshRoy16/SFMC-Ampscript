# HTTPPost

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Send a small JSON payload to an owned service.

## Syntax

```ampscript
HttpPost(urlEndpoint, contentTypeHeader, contentToPost, response, headerName1, headerValue1, [headerName2, headerValue2...] )
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `urlEndpoint` | string | Required | Destination HTTP(S) URL on port 80/443; use an owned test endpoint. |
| `contentTypeHeader` | string | Required | Request MIME type, for example application/json. |
| `contentToPost` | string | Required | Request-body string in the declared content type. |
| `response` | string | Output variable (required) | Output variable for response text; inspect together with the function’s HTTP-status return. |
| `headerName1` | string | Optional | Optional additional HTTP header name; repeat header/value pairs as needed. |
| `headerValue1` | string | Optional | Value for the corresponding additional HTTP header. |

## Return value

HTTP status code; the output variable receives the response body.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @httpStatus, @response
SET @httpStatus = HTTPPost("https://api.example.org/delivery", "application/json", '{"reference":"A-204"}', @response)
]%%
```

## Context and restrictions

Server-side HTTP; example endpoint is illustrative and must be replaced. The call sends data and can run during previews.

## Edge cases and common errors

Use ports 80/443. Header pairs are optional; Host and Content-Length are set by the platform. The Salesforce output-parameter description is ambiguous; distinguish returned status from body. Avoid retrying writes without endpoint deduplication.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-post.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

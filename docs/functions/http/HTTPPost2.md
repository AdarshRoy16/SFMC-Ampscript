# HTTPPost2

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Post to an owned endpoint with explicit error handling.

## Syntax

```ampscript
HttpPost2(urlEndpoint, contentTypeHeader, contentToPost, boolExceptionOnError, response, responseRowSet, headerName1, headerValue1, [headerName2, headerValue2...] )
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `urlEndpoint` | string | Required | Destination HTTP(S) URL on port 80/443; use an owned test endpoint. |
| `contentTypeHeader` | string | Required | Request MIME type, for example application/json. |
| `contentToPost` | string | Required | Request-body string in the declared content type. |
| `boolExceptionOnError` | boolean | Required position | true raises an HTTP error; false allows handling the result in subsequent code. |
| `response` | variable | Output variable; pass a variable when used | Output variable for response text; inspect together with the function’s HTTP-status return. |
| `responseRowSet` | variable | Output variable; pass a variable when used | Output variable receiving response data as a rowset. |
| `headerName1` | string | Optional | Optional additional HTTP header name; repeat header/value pairs as needed. |
| `headerValue1` | string | Optional | Value for the corresponding additional HTTP header. |

## Return value

HTTP status code, response output, and response rowset output.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @httpStatus, @response, @responseRows
SET @httpStatus = HTTPPost2("https://api.example.org/delivery", "application/json", '{"reference":"A-204"}', false, @response, @responseRows)
IF @httpStatus != 200 THEN
 Output(Concat("Service unavailable"))
ENDIF
]%%
```

## Context and restrictions

Server-side HTTP; replace the illustrative endpoint. Authenticate and deduplicate external writes in the surrounding application.

## Edge cases and common errors

The boolean false requests continued processing on error; inspect outputs. Ports are 80/443 and Host/Content-Length cannot be overridden. Non-200 success statuses may be valid for your endpoint; tailor the example check.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-post2.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# HTTPGet

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Retrieve a trusted static endpoint with an explicit fallback policy.

## Syntax

```ampscript
HTTPGet(httpGetUrl, [boolContinueOnError], [enumAllowEmptyContent], [functionStatusOutput])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `httpGetUrl` | string | Required | HTTP(S) endpoint URL using standard port 80 or 443. |
| `boolContinueOnError` | boolean | Optional | true continues on HTTP GET errors; false (default) stops processing on error. |
| `enumAllowEmptyContent` | integer | Optional | Empty-response policy: 0 allow (default), 1 raise an error, 2 skip subscriber. |
| `functionStatusOutput` | integer | Output variable; pass a variable when used | Output variable with function status, not HTTP status: 0, -1, -2, or -3; see errors below. |

## Return value

Response body string; separate output variable contains function status.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @body, @status
SET @body = HTTPGet("https://example.org/delivery-status.txt", true, 0, @status)
IF @status == 0 THEN
 Output(v(@body))
ELSE
 Output(Concat("Delivery status unavailable"))
ENDIF
]%%
```

## Context and restrictions

Server-side HTTP; replace the illustrative URL with an owned, trusted endpoint. Never evaluate an untrusted response as AMPscript.

## Edge cases and common errors

Only ports 80/443. Identical URLs can share a cached response within a send. Status is not the HTTP status code: 0 success, -1 URL not found, -2 request failed, -3 empty content. Empty policy 0 allows, 1 errors, 2 skips subscriber.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-http/mc-ampscript-reference-http-get.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

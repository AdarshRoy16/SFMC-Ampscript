# RequestParameter

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read a named form or URL parameter on a landing page.

## Syntax

```ampscript
RequestParameter(queryParameter)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `queryParameter` | string | Required | Name of the request/form parameter to retrieve. |

## Return value

Requested parameter value.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @reference
SET @reference = RequestParameter("orderRef")
IF Empty(@reference) THEN
 SET @reference = "Missing reference"
ENDIF
]%%
```

## Context and restrictions

Landing-page request/form processing; not a method for reading arbitrary subscriber attributes.

## Edge cases and common errors

Also reads encrypted CloudPagesURL parameters. QueryParameter and RequestParameter are backward-compatible equivalents. A parameter is untrusted input, even when it names a record; validate length, allowed characters, and access.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sites/mc-ampscript-reference-sites-request-parameter.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

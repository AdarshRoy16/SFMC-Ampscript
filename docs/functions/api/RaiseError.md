# RaiseError

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Stop an individual send when a required identifier is absent.

## Syntax

```ampscript
RaiseError(errorMessage, boolSkipCurrentOnly, apiErrorCode, apiErrorNumber, boolPreserveDataExt)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `errorMessage` | string | Required | Error text for RaiseError; fallback rendered content for content retrieval functions. |
| `boolSkipCurrentOnly` | boolean | Optional | true skips the current subscriber; false (default) stops the entire email job. |
| `apiErrorCode` | string | Optional | Custom error identifier for diagnostics; string code or numeric code respectively. |
| `apiErrorNumber` | number | Optional | Custom error identifier for diagnostics; string code or numeric code respectively. |
| `boolPreserveDataExt` | boolean | Optional | true retains preceding AMPscript DE writes when an error skips the subscriber; false does not retain them. |

## Return value

Raises a processing error; no normal return.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
IF _messagecontext == "SEND" THEN
 IF Empty(AttributeValue("OrderId")) THEN
  RaiseError("Order identifier is missing", true, "MISSING_ORDER", 2001, false)
 ENDIF
ENDIF
]%%
```

## Context and restrictions

Email sends; journey use affects the current send, not all future journey sends.

## Edge cases and common errors

Default skip-current flag false stops the entire job. true skips only the current subscriber. The final flag controls retaining prior AMPscript DE writes. This is error handling, not audience segmentation; tracking can include preprocessed messages that were skipped.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-raise-error.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

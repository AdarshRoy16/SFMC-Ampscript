# ContentBlockbyName

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Retrieve a reusable content fragment with a controlled fallback.

## Syntax

```ampscript
ContentBlockByName(contentBlockName, impressionRegionName, boolErrorOnMissingContentBlock, errorMessage, statusCode)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `contentBlockName` | string | Required | Full folder path and asset name in the relevant content repository. |
| `impressionRegionName` | string | Optional | Impression-tracking region name; tracking is supported in outbound messages. |
| `boolErrorOnMissingContentBlock` | boolean | Optional | true (default) raises for missing/invalid content; false permits fallback content. |
| `errorMessage` | string | Optional | Error text for RaiseError; fallback rendered content for content retrieval functions. |
| `statusCode` | number | Output variable; pass a variable when used | Output variable: 0 for successfully rendered content, -1 for missing/invalid content. |

## Return value

Rendered content string; status output 0 means success and -1 means missing/invalid content.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @html, @status
SET @html = ContentBlockbyName("Content Builder\Shared\ShippingFooter", "", false, "Delivery details unavailable", @status)
Output(v(@html))
]%%
```

## Context and restrictions

Content Builder blocks; asset IDs, keys, and paths are different identifiers.

## Edge cases and common errors

Create the referenced asset first. Missing-content errors default to true; pass false to use fallback text. Names require the full folder path. Included AMPscript executes, so prevent circular includes.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-block-by-name.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

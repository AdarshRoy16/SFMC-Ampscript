# TreatAsContent

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Evaluate a trusted, stored fragment as personalized content.

## Syntax

```ampscript
TreatAsContent(stringToReturn)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `stringToReturn` | string | Required | Trusted content string to evaluate, including any embedded personalization or AMPscript. |

## Return value

Rendered text; Estimated dispatch: 3 days here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @fragment
SET @fragment = "Estimated dispatch: %%=Add(1,2)=%% days"
Output(TreatAsContent(@fragment))
]%%
```

## Context and restrictions

Marketing Cloud Engagement server-side content rendering; asset repository and feature availability must match the function.

## Edge cases and common errors

Embedded AMPscript and personalization are evaluated. Never execute visitor-supplied content. Ordinary retrieved strings are not automatically evaluated.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-treat-as-content.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

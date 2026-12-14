# BuildOptionList

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Generate options for a delivery-mode selector.

## Syntax

```ampscript
BuildOptionList(defaultSelection, option1Value, option1Text, [option2Value, option2Text] ... )
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `defaultSelection` | string or number | Required | Option value to mark as initially selected. |
| `option1Value` | string | Required | Submitted value of an option; append more value/text pairs for more options. |
| `option1Text` | string | Required | Visible option label paired with its submitted value. |

## Return value

HTML option elements, with collect selected.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
<select name="delivery">
%%=BuildOptionList("collect", "ship", "Home delivery", "collect", "Store collection")=%%
</select>
```

## Context and restrictions

Web forms on landing pages; generated markup alone does not process submissions.

## Edge cases and common errors

Repeat value/text pairs for additional options. Use controlled labels and values; do not assume automatic HTML escaping.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-build-option-list.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# OutputLine

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Emit a function result followed by a text newline.

## Syntax

```ampscript
OutputLine(value)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `value` | AMPscript function | Required | Nested function call whose result is written to rendered content. |

## Return value

Writes the result followed by CRLF.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
OutputLine(Concat("Item: ", "Notebook"))
OutputLine(Concat("Quantity: ", 2))
]%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

Pass a nested function. CRLF is useful in plain text; HTML usually needs a br or block element for visible line separation.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-output-line.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

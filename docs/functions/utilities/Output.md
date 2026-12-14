# Output

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Emit a function result from a code block.

## Syntax

```ampscript
Output(value)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `value` | AMPscript function | Required | Nested function call whose result is written to rendered content. |

## Return value

Writes the nested function result into rendered content.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
Output(Concat("Collection window: ", "14:00–16:00"))
]%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

Pass a function call, such as v(@value), rather than a bare literal or variable. Output does not escape HTML.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-output.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

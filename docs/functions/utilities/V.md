# V

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Render the current value of a variable.

## Syntax

```ampscript
v(variableName)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `variableName` | string | Required | Variable whose current value is rendered. |

## Return value

The variable value; A-204 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @reference
SET @reference = "A-204"
]%%
Reference: %%=v(@reference)=%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

Set the variable before output. This performs no HTML escaping; avoid placing untrusted text into markup without encoding.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-v.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

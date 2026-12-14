# Concat

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Build a readable label from multiple values.

## Syntax

```ampscript
Concat(string1, string2, [string3], ...)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `string1` | string | Required | Text fragment to join; additional fragments may follow. |
| `string2` | string | Required | Text fragment to join; additional fragments may follow. |

## Return value

Text; Order A-204 is ready.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=Concat("Order ", "A-204", " is ready")=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

Append further arguments to join more values. This performs no HTML escaping or URL encoding.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-concat.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

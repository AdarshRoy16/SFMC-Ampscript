# IsPhoneNumber

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Check a phone string against North American numbering rules.

## Syntax

```ampscript
IsPhoneNumber(phoneNumber)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `phoneNumber` | string | Required | Phone string; include country code for UpsertContact. IsPhoneNumber checks NANP formatting. |

## Return value

Boolean indicating the NANP-format check.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=IsPhoneNumber("415-555-0128")=%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

International numbers outside NANP return false. This is not an active-number or consent check; documented 922/926 false positives require additional validation.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-is-phone-number.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

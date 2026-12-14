# IsEmailAddress

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Check address structure before using a submitted value.

## Syntax

```ampscript
IsEmailAddress(emailAddress)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `emailAddress` | String | Required | Email-address text to inspect; structural checks do not establish deliverability. |

## Return value

Boolean indicating syntactic acceptance.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=IsEmailAddress("receipts@example.org")=%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

It does not verify delivery, domain existence, ownership, or consent.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-is-email-address.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

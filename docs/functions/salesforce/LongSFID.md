# LongSFID

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Normalize a 15-character Salesforce ID for case-insensitive storage.

## Syntax

```ampscript
LongSFID(shortSfid)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `shortSfid` | string | Required | Valid 15-character Salesforce record identifier. |

## Return value

18-character Salesforce ID string.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=LongSFID("001000000000ABC")=%%
```

## Context and restrictions

Marketing Cloud Engagement and the applicable CRM integration. See function-specific prerequisites.

## Edge cases and common errors

Input must be a valid 15-character ID. Conversion does not prove the record exists or grant access.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-salesforce/mc-ampscript-reference-salesforce-long-sfid.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# ClaimRowValue

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Reserve a coupon while handling exhausted inventory.

## Syntax

```ampscript
ClaimRowValue(dataExt, returnValueColumn, claimColumn, valueIfClaimed, claimantColumn1, claimantValue1, [claimantColumn2, claimantValue2 ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExt` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |
| `returnValueColumn` | string | Required | Column whose value is returned. |
| `claimColumn` | string | Required | Required non-nullable Boolean claim marker with default false. |
| `valueIfClaimed` | string | Required | Fallback returned when no unclaimed row remains. |
| `claimantColumn` | string | Required | Column recording the claimant; more claimant column/value pairs may follow. |
| `claimantValue` | string | Required | Value written to the corresponding claimant column. |

## Return value

Requested field from a claimed row, or the supplied exhaustion fallback.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @code
IF _messagecontext == "SEND" THEN
 SET @code = ClaimRowValue("DemoCoupons", "Code", "IsClaimed", "NO-COUPON", "SubscriberKey", _subscriberkey)
 Output(v(@code))
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Engagement DE processing. See the setup guide and use the email/web write variant appropriate to your channel.

## Edge cases and common errors

Hard-code the DE name. Use a required Boolean claim field defaulting false; optional ClaimedDate must be nullable Date. Fallback is for no available row, not a blanket database-error handler.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-claim-row-value.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

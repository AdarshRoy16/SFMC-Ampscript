# ClaimRow

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Reserve an unused coupon and retrieve its row.

## Syntax

```ampscript
ClaimRow(dataExt, claimColumn, claimantColumn1, claimantValue1, [claimantColumn2, claimantValue2 ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExt` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |
| `claimColumn` | string | Required | Required non-nullable Boolean claim marker with default false. |
| `claimantColumn` | string | Required | Column recording the claimant; more claimant column/value pairs may follow. |
| `claimantValue` | string | Required | Value written to the corresponding claimant column. |

## Return value

Claimed row object; also marks that row as claimed.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @coupon
IF _messagecontext == "SEND" THEN
 SET @coupon = ClaimRow("DemoCoupons", "IsClaimed", "SubscriberKey", _subscriberkey)
 Output(Field(@coupon, "Code"))
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Engagement DE processing. See the setup guide and use the email/web write variant appropriate to your channel.

## Edge cases and common errors

Hard-code the DE name. IsClaimed must be required Boolean with default false. Exhaustion raises an exception. Optional nullable Date ClaimedDate is populated automatically. Guard previews and plan retry/deduplication behavior.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-claim-row.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

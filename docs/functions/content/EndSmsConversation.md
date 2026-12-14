# EndSmsConversation

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

End a MobileConnect conversation for a particular number pair.

## Syntax

```ampscript
EndSmsConversation(originationNumber, destinationNumber)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `originationNumber` | string | Required | Provisioned MobileConnect short/long code used by this conversation. |
| `destinationNumber` | string | Required | Contact phone number including country code. |

## Return value

true on success; failure raises an exception rather than returning false.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
VAR @result
SET @result = EndSmsConversation("12345", "14155550128")
]%%
```

## Context and restrictions

MobileConnect SMS conversation processing; requires configured keywords and provisioned numbers. Not supported in conversation-based templates such as Double Opt-In or Info Capture.

## Edge cases and common errors

Replace the fictional short code and destination with provisioned test numbers. Include destination country code. Conversation state is not a substitute for consent or opt-in.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sms/mc-ampscript-reference-sms-end-sms-conversation.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

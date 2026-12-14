# _messageContext

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Inspect where content is being evaluated before executing a send-only action.

## Syntax

```ampscript
_messagecontext
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

No parameters. This is a built-in variable, not a callable function.

## Return value

Built-in string variable; no function call.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
IF _messagecontext == "SEND" THEN
 Output(Concat("Prepared for delivery"))
ELSE
 Output(Concat("Preview or web context"))
ENDIF
]%%
```

## Context and restrictions

Message and page rendering contexts; use the documented variable directly without parentheses.

## Edge cases and common errors

Values include SEND, PREVIEW, VALIDATION, VAWP, LANDINGPAGE, LINKRESOLUTION, FTAF, SITE, SMS, and SOCIAL. A SEND check is a rendering guard, not authentication or deduplication.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/guide/mc-ampscript-guide-language-basics-personalization-strings-message-context.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

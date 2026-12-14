# If

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Run a block only when its condition is met.

## Syntax

```ampscript
IF condition THEN
  /* statements */
ELSEIF otherCondition THEN
  /* statements */
ELSE
  /* statements */
ENDIF
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `condition` | boolean expression | Required | Expression controlling a statement block; this is not a positional function parameter. |

## Return value

No function return; the selected block executes.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @points
SET @points = 620
IF @points >= 500 THEN
 Output(Concat("Reward unlocked"))
ELSE
 Output(Concat("Keep collecting points"))
ENDIF
]%%
```

## Context and restrictions

Server-side Engagement expressions and content blocks; subscriber-dependent values require the relevant rendering context.

## Edge cases and common errors

This is a statement, not If(...). Close with ENDIF; ELSEIF adds branches and only one ELSE is allowed.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/guide/mc-ampscript-guide-language-basics-if-statements.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

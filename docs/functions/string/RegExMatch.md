# RegExMatch

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Extract the numeric portion of a structured order reference.

## Syntax

```ampscript
RegExMatch(sourceString, regExPattern, returnValue, [option1, option2, ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `sourceString` | string | Required | Original text to inspect or transform; unchanged source remains available to the caller. |
| `regExPattern` | string | Required | Regular expression compatible with the target product’s regex engine. |
| `returnValue` | number or string | Required | Regex group number or name; 0 requests the entire match. |
| `option` | string | Optional | Optional regex setting such as IgnoreCase, Multiline, Singleline, IgnorePatternWhitespace, or ExplicitCapture; repeat as needed. |

## Return value

Matching group text; 2048 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=RegExMatch("ORD-2048", "^ORD-([0-9]+)$", 1)=%%
```

## Context and restrictions

Server-side text processing in Engagement messages and pages; conversion and matching do not escape HTML or validate business data.

## Edge cases and common errors

Group 0 selects the full match; use a group ordinal or name. Optional options include IgnoreCase and Multiline. Invalid patterns fail. Engagement uses .NET regex; Next supports a different subset.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-string/mc-ampscript-reference-string-regex-match.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

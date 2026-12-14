# WATP

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Insert one WAT-supplied value into a configured tracking template.

## Syntax

```ampscript
WATP(position)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `position` | number | Required | 1-based position of the value supplied after the WAT parameter-set key. |

## Return value

Replacement value at the specified 1-based position; autumn here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
Configured tracking fragment: campaign=%%=WATP(1)=%%
Email-side invocation: %%=WAT("delivery-campaign", "autumn")=%%
```

## Context and restrictions

Web Analytics Connector Sender Profile tracking configuration; standalone content calls are not a general personalization API.

## Edge cases and common errors

Use inside the configured tracking parameter template. The shared Salesforce reference describes positional substitution but provides no standalone WATP parameter table.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-wat.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

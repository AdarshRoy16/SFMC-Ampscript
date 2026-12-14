# DataExtensionRowCount

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Check the size of a reference table.

## Syntax

```ampscript
DataExtensionRowCount(dataExtensionName)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `dataExtensionName` | string | Required | Data extension name; not its external key. Claim functions require a literal name. |

## Return value

Number of rows in the named DE.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=DataExtensionRowCount("DemoProducts")=%%
```

## Context and restrictions

Marketing Cloud Engagement DE processing. See the setup guide and use the email/web write variant appropriate to your channel.

## Edge cases and common errors

Use the DE name rather than external key. This counts all rows; use RowCount on a filtered rowset for match counts.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-data-extension/mc-ampscript-reference-data-extension-de-row-count.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

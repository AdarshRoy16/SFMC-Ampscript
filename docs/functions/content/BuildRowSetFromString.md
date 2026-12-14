# BuildRowSetFromString

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Split a simple delimited list into rows.

## Syntax

```ampscript
BuildRowSetFromString(sourceData, delimiter)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `sourceData` | string | Required | Delimited text to split into a single-column rowset. |
| `delimiter` | string | Required | Separator used to divide the source text. |

## Return value

Rowset with one unnamed column; example displays paper.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = BuildRowSetFromString("pen|paper|clip", "|")
Output(Field(Row(@rows, 2), 1))
]%%
```

## Context and restrictions

Marketing Cloud Engagement server-side content rendering; asset repository and feature availability must match the function.

## Edge cases and common errors

Access the column by ordinal 1. This is not a CSV parser with quoting rules; test adjacent/trailing delimiters if those are possible.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-build-rowset-from-string.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

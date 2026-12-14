# BuildRowSetFromXML

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read selected nodes from a small XML document.

## Syntax

```ampscript
BuildRowSetFromXml(xmlData, xpathExpression, boolReturnEmptyOnError)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `xmlData` | string | Required | Well-formed XML input document. |
| `xpathExpression` | string | Required | XPath selecting the XML nodes to expose as rows. |
| `boolReturnEmptyOnError` | boolean | Required | Despite the name: Salesforce documents false as empty rowset on syntax/XPath error, true as exception. |

## Return value

Rowset of selected XML nodes; Pen here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = BuildRowSetFromXML("<items><item>Pen</item></items>", "/items/item", false)
IF RowCount(@rows) > 0 THEN
 Output(Field(Row(@rows, 1), "Value"))
ENDIF
]%%
```

## Context and restrictions

Marketing Cloud Engagement server-side content rendering; asset repository and feature availability must match the function.

## Edge cases and common errors

The flag is counterintuitive: Salesforce documents false as empty rowset on syntax/XPath error and true as exception. Test malformed XML and namespaces in the target BU.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-build-rowset-from-xml.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# TransformXML

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Transform structured XML using a controlled XSL stylesheet.

## Syntax

```ampscript
TransformXML(xmlDocument, xslDocument)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `xmlDocument` | string | Required | Well-formed XML input document. |
| `xslDocument` | string | Required | Well-formed XSL stylesheet used to transform the XML. |

## Return value

Transformation result text; Order A-204 here.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @xml, @xsl
SET @xml = "<order><id>A-204</id></order>"
SET @xsl = '<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform"><xsl:template match="/">Order <xsl:value-of select="order/id"/></xsl:template></xsl:stylesheet>'
Output(TransformXML(@xml, @xsl))
]%%
```

## Context and restrictions

Marketing Cloud Engagement server-side content rendering; asset repository and feature availability must match the function.

## Edge cases and common errors

Both inputs must be valid documents with correct namespaces. Avoid visitor-controlled stylesheets and test unsupported XSL constructs.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-transform-xml.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

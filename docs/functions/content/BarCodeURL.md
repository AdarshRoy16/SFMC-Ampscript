# BarCodeURL

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Generate a scannable order reference image.

## Syntax

```ampscript
BarCodeURL(valueToConvert, barcodeType, width, height, checksumValue, boolShowText, altText, rotation, boolTransparentBG)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `valueToConvert` | string | Required | Text to encode as a barcode; allowed characters depend on barcodeType. |
| `barcodeType` | string | Required | Barcode code such as code128auto; supported types and input lengths are listed in the official table. |
| `width` | number | Required | Output image dimension in pixels. |
| `height` | number | Required | Output image dimension in pixels. |
| `checksumValue` | string | Optional | Checksum to use where required by the barcode symbology. |
| `boolShowText` | boolean | Optional | true/1 prints the encoded value below the barcode. |
| `altText` | string | Optional | Alternate caption used when boolShowText is false. |
| `rotation` | number | Optional | Barcode orientation: 0, 90, 180, or 270 degrees. |
| `boolTransparentBG` | boolean | Optional | true/1 uses transparency; otherwise the background is white. |

## Return value

URL for the generated barcode image.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
<img src="%%=BarCodeURL("A2048", "code128auto", 240, 80)=%%" alt="Order barcode">
```

## Context and restrictions

Marketing Cloud Engagement server-side content rendering; asset repository and feature availability must match the function.

## Edge cases and common errors

Maximum two calls per message/page. QR codes are unsupported. Barcode type controls accepted characters and checksums; verify the rendered code with a scanner. Rotation accepts 0, 90, 180, 270.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-barcode-url.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

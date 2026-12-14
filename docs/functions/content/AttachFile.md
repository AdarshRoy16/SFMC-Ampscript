# AttachFile

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Attach a prepared document to an email.

## Syntax

```ampscript
AttachFile(fileLocationType, fileLocation, attachmentFileName, boolViewOnWeb, viewOnWebLocation, viewOnWebFileName, viewOnWebDuration, boolContentDispositionAttachment)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `fileLocationType` | string | Required | One of http, ftp, or contentbuilder. |
| `fileLocation` | string | Required | HTTP URL, Enhanced FTP Import-folder filename, or Content Builder external key; maximum 2,088 characters. |
| `attachmentFileName` | string | Optional | Recipient-facing attachment filename; omitted values use source/header-derived naming. |
| `boolViewOnWeb` | boolean | Optional | Enable a web-view file link; supported only for an http attachment. |
| `viewOnWebLocation` | string | Optional | URL of the web-view file; required when boolViewOnWeb is true; http attachments only. |
| `viewOnWebFileName` | string | Optional | Web-view filename; http attachments only. |
| `viewOnWebDuration` | number | Optional | Number of days the web-view link is shown; http attachments only. |
| `boolContentDispositionAttachment` | boolean | Optional | true requests attachment disposition; false requests inline disposition. |

## Return value

Adds an email attachment; no useful scalar result.

## Practical example

This example changes account data or workflow state. Use the dedicated test setup described in the setup guide.

```ampscript
%%[
AttachFile("contentbuilder", "delivery-guide-pdf", "DeliveryGuide.pdf")
]%%
```

## Context and restrictions

Outbound email with the attachment feature enabled; do not infer CloudPages download behavior.

## Edge cases and common errors

Enable AMPscript attachments through Salesforce first. HTTP, Enhanced FTP Import-folder names, and Content Builder keys use different location formats. HTTP-only web-view options require a URL when enabled. A missing or inaccessible file can disrupt the send. Shared Content Builder/Portfolio content is unsupported: files must belong to the sending account. An HTTP server timeout after 30 seconds reschedules the send for 15 minutes later.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-content/mc-ampscript-reference-content-attach-file.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

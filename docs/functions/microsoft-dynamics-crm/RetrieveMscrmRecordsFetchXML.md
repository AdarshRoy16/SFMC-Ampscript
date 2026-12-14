# RetrieveMscrmRecordsFetchXML

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Use a controlled FetchXML query for richer Dynamics retrieval.

## Syntax

```ampscript
RetrieveMscrmRecordsFetchXML(fetchXmlQuery)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `fetchXmlQuery` | string | Required | Complete Dynamics FetchXML query string. |

## Return value

Rowset from the FetchXML result.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = RetrieveMscrmRecordsFetchXML('<fetch top="5"><entity name="account"><attribute name="accountid"/><attribute name="name"/><order attribute="name"/></entity></fetch>')
Output(RowCount(@rows))
]%%
```

## Context and restrictions

Requires a configured Marketing Cloud Engagement–Dynamics CRM integration and appropriate CRM permissions. This is connector-specific, not a generic Dynamics Web API.

## Edge cases and common errors

Validate XML and logical names. Do not concatenate unescaped form input into FetchXML; connector permissions and query support still apply.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-mscrm/mc-ampscript-reference-microsoft-dynamics-crm-retrieve-records-fetch-xml.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

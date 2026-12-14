# RetrieveSalesforceJobSources

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Inspect the source audiences of a Salesforce send.

## Syntax

```ampscript
RetrieveSalesforceJobSources(jobId)
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `jobId` | number | Required | Numeric job ID of a Salesforce send whose source audiences are required. |

## Return value

Rowset exposing SourceID, SourceType, and IsInclusionSource.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @sources
SET @sources = RetrieveSalesforceJobSources(2048)
IF RowCount(@sources) > 0 THEN
 Output(Field(Row(@sources, 1), "SourceID"))
ENDIF
]%%
```

## Context and restrictions

Salesforce sends with source metadata; requires a relevant connected send job.

## Edge cases and common errors

Use an actual Salesforce-send job ID. Canceled jobs can still return sources; this is not a completion-status check.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-salesforce/mc-ampscript-reference-salesforce-retrieve-job-sources.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

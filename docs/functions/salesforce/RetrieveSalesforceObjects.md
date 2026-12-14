# RetrieveSalesforceObjects

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read a contact’s CRM fields using a unique lookup.

## Syntax

```ampscript
RetrieveSalesforceObjects(objectName, fieldsToRetrieve, queryFieldName1, queryFieldOperator1, queryFieldValue1, [queryFieldName2, queryFieldOperator2, queryFieldValue2 ...])
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

| Parameter | Type | Requirement | Meaning |
| --- | --- | --- | --- |
| `objectName` | string | Required | SOAP type or Salesforce object API name, as appropriate to this function. |
| `fieldsToRetrieve` | string | Required | Comma-separated API/logical field names to include in returned records. |
| `queryFieldName1` | string | Required | Field name used by a retrieval condition. |
| `queryFieldOperator1` | string | Required | Comparison operator supported by the connector, for example =. |
| `queryFieldValue1` | string | Required | Match value for the retrieval condition; additional Salesforce condition triples are ANDed. |

## Return value

Rowset containing requested fields; zero rows when no record matches.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @rows
SET @rows = RetrieveSalesforceObjects("Contact", "Id,FirstName", "Email", "=", "demo204@example.org")
IF RowCount(@rows) == 1 THEN
 Output(Field(Row(@rows, 1), "FirstName"))
ENDIF
]%%
```

## Context and restrictions

Engagement requires Marketing Cloud Connect. Next availability differs; this repository’s examples target Engagement.

## Edge cases and common errors

Maximum 1,000 rows. Additional field/operator/value triples are ANDed. Email can be non-unique; verify the count or match a CRM ID. Errors can come from object/field permissions.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-salesforce/mc-ampscript-reference-salesforce-retrieve-objects.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

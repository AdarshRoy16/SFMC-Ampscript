# SFMC-Ampscript

A categorized AMPscript reference for Salesforce Marketing Cloud Engagement, covering all **145 entries across 14 categories** in the [requested AMPscript.com index](https://ampscript.com/ampscript-functions/), checked on **14 December 2026**. The inventory includes 143 callable functions, the `If` statement, and the `_messageContext` variable. It is a snapshot of that index, not a claim to cover every function Salesforce has added elsewhere.

Each entry includes syntax, parameter roles and types, return behavior, an original practical example, context restrictions, edge cases, common errors, and a direct Salesforce reference. Examples target **Marketing Cloud Engagement**; do not assume parity with Marketing Cloud Next.

## Start here

- [Example setup and sample data](docs/example-setup.md): required DE schemas, assets, placeholders, channel selection, and safe test workflow.
- [Usage and troubleshooting](docs/usage.md): variables, optional arguments, rendering contexts, rowsets, dates, and failure handling.
- [Verification and known source discrepancies](docs/verification.md): scope, coverage, limitations, and source corrections.
- [Original introductory README](docs/legacy/original-readme.md): preserved byte-for-byte from the starting commit; retained as historical learning material, not a statement of current function equivalence with Excel.
- [Machine-readable function catalog](data/functions.json) and [source inventory](data/source-index.json).

## Search

Use your browser’s Find command on this page, GitHub’s repository search (for example `repo:AdarshRoy16/SFMC-Ampscript ClaimRow`), or search a local checkout:

```sh
rg -n 'ClaimRow|CloudPagesURL|case-sensitive' README.md docs/functions
python3 scripts/verify_docs.py
```

## Function index

### API

| Entry | Purpose |
| --- | --- |
| [AddObjectArrayItem](docs/functions/api/AddObjectArrayItem.md) | Add a nested attribute to a Subscriber object. |
| [CreateObject](docs/functions/api/CreateObject.md) | Build a SOAP API object before setting its properties. |
| [InvokeCreate](docs/functions/api/InvokeCreate.md) | Persist a newly constructed Subscriber object. |
| [InvokeDelete](docs/functions/api/InvokeDelete.md) | Delete a specifically identified test Subscriber. |
| [InvokeExecute](docs/functions/api/InvokeExecute.md) | Execute a configured SOAP action and inspect per-item results. |
| [InvokePerform](docs/functions/api/InvokePerform.md) | Run a SOAP Perform action on an identified object. |
| [InvokeRetrieve](docs/functions/api/InvokeRetrieve.md) | Read a small set of Subscriber properties through SOAP. |
| [InvokeUpdate](docs/functions/api/InvokeUpdate.md) | Persist changes to an existing Subscriber. |
| [RaiseError](docs/functions/api/RaiseError.md) | Stop an individual send when a required identifier is absent. |
| [SetObjectProperty](docs/functions/api/SetObjectProperty.md) | Assign a property on a newly constructed API object. |

### Contacts

| Entry | Purpose |
| --- | --- |
| [UpsertContact](docs/functions/contacts/UpsertContact.md) | Set a MobileConnect attribute by phone number. |

### Content

| Entry | Purpose |
| --- | --- |
| [AttachFile](docs/functions/content/AttachFile.md) | Attach a prepared document to an email. |
| [BarCodeURL](docs/functions/content/BarCodeURL.md) | Generate a scannable order reference image. |
| [BeginImpressionRegion](docs/functions/content/BeginImpressionRegion.md) | Start tracking a particular offer region. |
| [BuildOptionList](docs/functions/content/BuildOptionList.md) | Generate options for a delivery-mode selector. |
| [BuildRowSetFromString](docs/functions/content/BuildRowSetFromString.md) | Split a simple delimited list into rows. |
| [BuildRowSetFromXML](docs/functions/content/BuildRowSetFromXML.md) | Read selected nodes from a small XML document. |
| [ContentArea](docs/functions/content/ContentArea.md) | Retrieve a reusable content fragment with a controlled fallback. |
| [ContentAreaByName](docs/functions/content/ContentAreaByName.md) | Retrieve a reusable content fragment with a controlled fallback. |
| [ContentBlockbyId](docs/functions/content/ContentBlockbyId.md) | Retrieve a reusable content fragment with a controlled fallback. |
| [ContentBlockbyKey](docs/functions/content/ContentBlockbyKey.md) | Retrieve a reusable content fragment with a controlled fallback. |
| [ContentBlockbyName](docs/functions/content/ContentBlockbyName.md) | Retrieve a reusable content fragment with a controlled fallback. |
| [ContentImagebyID](docs/functions/content/ContentImagebyID.md) | Render an image asset with a fallback. |
| [ContentImagebyKey](docs/functions/content/ContentImagebyKey.md) | Render an image asset with a fallback. |
| [CreateSmsConversation](docs/functions/content/CreateSmsConversation.md) | Start a MobileConnect conversation with its next expected keyword. |
| [EndImpressionRegion](docs/functions/content/EndImpressionRegion.md) | Close a previously opened tracking region. |
| [EndSmsConversation](docs/functions/content/EndSmsConversation.md) | End a MobileConnect conversation for a particular number pair. |
| [GetPortfolioItem](docs/functions/content/GetPortfolioItem.md) | Read the contents of a Classic Portfolio file. |
| [Image](docs/functions/content/Image.md) | Render an image asset with a fallback. |
| [_messageContext](docs/functions/content/_messageContext.md) | Inspect where content is being evaluated before executing a send-only action. |
| [SetSmsConversationNextKeyword](docs/functions/content/SetSmsConversationNextKeyword.md) | Change the keyword expected in an existing conversation. |
| [TransformXML](docs/functions/content/TransformXML.md) | Transform structured XML using a controlled XSL stylesheet. |
| [TreatAsContent](docs/functions/content/TreatAsContent.md) | Evaluate a trusted, stored fragment as personalized content. |
| [TreatAsContentArea](docs/functions/content/TreatAsContentArea.md) | Cache a trusted virtual content area by key during a send. |
| [WAT](docs/functions/content/WAT.md) | Resolve a configured Web Analytics Connector parameter set. |
| [WATP](docs/functions/content/WATP.md) | Insert one WAT-supplied value into a configured tracking template. |

### Data Extension

| Entry | Purpose |
| --- | --- |
| [ClaimRow](docs/functions/data-extension/ClaimRow.md) | Reserve an unused coupon and retrieve its row. |
| [ClaimRowValue](docs/functions/data-extension/ClaimRowValue.md) | Reserve a coupon while handling exhausted inventory. |
| [DataExtensionRowCount](docs/functions/data-extension/DataExtensionRowCount.md) | Check the size of a reference table. |
| [DeleteData](docs/functions/data-extension/DeleteData.md) | Delete matching demonstration records. |
| [DeleteDE](docs/functions/data-extension/DeleteDE.md) | Delete matching demonstration records. |
| [ExecuteFilter](docs/functions/data-extension/ExecuteFilter.md) | Run a saved data-extension filter for a web product listing. |
| [ExecuteFilterOrderedRows](docs/functions/data-extension/ExecuteFilterOrderedRows.md) | Run a saved data-extension filter for a web product listing. |
| [Field](docs/functions/data-extension/Field.md) | Read a field from a row with explicit missing-field behavior. |
| [InsertData](docs/functions/data-extension/InsertData.md) | Insert a new demonstration preference record. |
| [InsertDE](docs/functions/data-extension/InsertDE.md) | Insert a new demonstration preference record. |
| [Lookup](docs/functions/data-extension/Lookup.md) | Read one product attribute using a unique key. |
| [LookupOrderedRows](docs/functions/data-extension/LookupOrderedRows.md) | Retrieve sorted matching products. |
| [LookupOrderedRowsCS](docs/functions/data-extension/LookupOrderedRowsCS.md) | Retrieve sorted matching products. |
| [LookupRows](docs/functions/data-extension/LookupRows.md) | Retrieve unordered matching products. |
| [LookupRowsCS](docs/functions/data-extension/LookupRowsCS.md) | Retrieve unordered matching products. |
| [Row](docs/functions/data-extension/Row.md) | Select one row before reading its fields. |
| [RowCount](docs/functions/data-extension/RowCount.md) | Count results before accessing them. |
| [UpdateData](docs/functions/data-extension/UpdateData.md) | Change a preference on matching existing rows. |
| [UpdateDE](docs/functions/data-extension/UpdateDE.md) | Change a preference on matching existing rows. |
| [UpsertData](docs/functions/data-extension/UpsertData.md) | Insert a preference when absent, or update an existing match. |
| [UpsertDE](docs/functions/data-extension/UpsertDE.md) | Insert a preference when absent, or update an existing match. |

### Date Time

| Entry | Purpose |
| --- | --- |
| [DateAdd](docs/functions/date-time/DateAdd.md) | Calculate a reminder date from a known date. |
| [DateDiff](docs/functions/date-time/DateDiff.md) | Measure the gap between two dates. |
| [DateParse](docs/functions/date-time/DateParse.md) | Interpret a timestamp with an explicit UTC preference. |
| [DatePart](docs/functions/date-time/DatePart.md) | Extract one component for a date-based rule. |
| [GetSendTime](docs/functions/date-time/GetSendTime.md) | Read send timing rather than a later web rendering time. |
| [LocalDateToSystemDate](docs/functions/date-time/LocalDateToSystemDate.md) | Convert a Business Unit local timestamp for system-time comparison. |
| [Now](docs/functions/date-time/Now.md) | Capture the runtime clock or preserve the original send timestamp. |
| [SystemDateToLocalDate](docs/functions/date-time/SystemDateToLocalDate.md) | Display a system timestamp in the Business Unit timezone. |

### Encryption

| Entry | Purpose |
| --- | --- |
| [Base64Decode](docs/functions/encryption/Base64Decode.md) | Restore text from a known Base64 payload. |
| [Base64Encode](docs/functions/encryption/Base64Encode.md) | Encode a small UTF-8 payload for transport. |
| [DecryptSymmetric](docs/functions/encryption/DecryptSymmetric.md) | Restore text using the exact encryption settings. |
| [EncryptSymmetric](docs/functions/encryption/EncryptSymmetric.md) | Protect text with symmetric encryption. |
| [GUID](docs/functions/encryption/GUID.md) | Generate an identifier for a correlation record. |
| [MD5](docs/functions/encryption/MD5.md) | Produce a deterministic fingerprint of text. |
| [SHA1](docs/functions/encryption/SHA1.md) | Produce a deterministic fingerprint of text. |
| [SHA256](docs/functions/encryption/SHA256.md) | Produce a deterministic fingerprint of text. |

### HTTP

| Entry | Purpose |
| --- | --- |
| [HTTPGet](docs/functions/http/HTTPGet.md) | Retrieve a trusted static endpoint with an explicit fallback policy. |
| [HTTPPost](docs/functions/http/HTTPPost.md) | Send a small JSON payload to an owned service. |
| [HTTPPost2](docs/functions/http/HTTPPost2.md) | Post to an owned endpoint with explicit error handling. |
| [HTTPRequestHeader](docs/functions/http/HTTPRequestHeader.md) | Read a standard inbound request header on a landing page. |
| [IsCHTMLBrowser](docs/functions/http/IsCHTMLBrowser.md) | Recognize a legacy compact-HTML user agent. |
| [RedirectTo](docs/functions/http/RedirectTo.md) | Preserve email tracking for a dynamically assembled link. |
| [URLEncode](docs/functions/http/URLEncode.md) | Encode an individual query value before constructing a URL. |
| [WrapLongURL](docs/functions/http/WrapLongURL.md) | Resolve a shorter form for an unwieldy image URL. |

### Math

| Entry | Purpose |
| --- | --- |
| [Add](docs/functions/math/Add.md) | Combine a basket subtotal and delivery charge. |
| [Divide](docs/functions/math/Divide.md) | Calculate an average cost per item. |
| [FormatCurrency](docs/functions/math/FormatCurrency.md) | Present an amount using a selected currency locale. |
| [FormatNumber](docs/functions/math/FormatNumber.md) | Present a calculated ratio or amount with a numeric format. |
| [Mod](docs/functions/math/Mod.md) | Determine how many items remain after forming full packs. |
| [Multiply](docs/functions/math/Multiply.md) | Calculate a line total from quantity and unit price. |
| [Random](docs/functions/math/Random.md) | Choose a variant number for a small content experiment. |
| [Subtract](docs/functions/math/Subtract.md) | Calculate a balance after applying credit. |

### Microsoft Dynamics CRM

| Entry | Purpose |
| --- | --- |
| [AddMscrmListMember](docs/functions/microsoft-dynamics-crm/AddMscrmListMember.md) | Add a test contact to a Dynamics marketing list. |
| [CreateMscrmRecord](docs/functions/microsoft-dynamics-crm/CreateMscrmRecord.md) | Create a test account in the connected Dynamics organization. |
| [DescribeMscrmEntities](docs/functions/microsoft-dynamics-crm/DescribeMscrmEntities.md) | Discover logical entity names before constructing a query. |
| [DescribeMscrmEntityAttributes](docs/functions/microsoft-dynamics-crm/DescribeMscrmEntityAttributes.md) | Inspect fields available on a Dynamics entity. |
| [RetrieveMscrmRecords](docs/functions/microsoft-dynamics-crm/RetrieveMscrmRecords.md) | Read accounts matching an explicit Dynamics condition. |
| [RetrieveMscrmRecordsFetchXML](docs/functions/microsoft-dynamics-crm/RetrieveMscrmRecordsFetchXML.md) | Use a controlled FetchXML query for richer Dynamics retrieval. |
| [SetStateMscrmRecord](docs/functions/microsoft-dynamics-crm/SetStateMscrmRecord.md) | Change the state of a known test Dynamics account. |
| [UpdateMscrmRecords](docs/functions/microsoft-dynamics-crm/UpdateMscrmRecords.md) | Apply one field change to an explicit set of test Dynamics records. |
| [UpsertMscrmRecord](docs/functions/microsoft-dynamics-crm/UpsertMscrmRecord.md) | Find the newest matching account, updating it or creating it when absent. |

### Salesforce

| Entry | Purpose |
| --- | --- |
| [CreateSalesforceObject](docs/functions/salesforce/CreateSalesforceObject.md) | Create a test case through Marketing Cloud Connect. |
| [LongSFID](docs/functions/salesforce/LongSFID.md) | Normalize a 15-character Salesforce ID for case-insensitive storage. |
| [RetrieveSalesforceJobSources](docs/functions/salesforce/RetrieveSalesforceJobSources.md) | Inspect the source audiences of a Salesforce send. |
| [RetrieveSalesforceObjects](docs/functions/salesforce/RetrieveSalesforceObjects.md) | Read a contact’s CRM fields using a unique lookup. |
| [UpdateSingleSalesforceObject](docs/functions/salesforce/UpdateSingleSalesforceObject.md) | Update one field on a known test CRM record. |

### Sites

| Entry | Purpose |
| --- | --- |
| [AuthenticatedEmployeeID](docs/functions/sites/AuthenticatedEmployeeID.md) | Read the authenticated visitor’s employee ID. |
| [AuthenticatedEmployeeNotificationAddress](docs/functions/sites/AuthenticatedEmployeeNotificationAddress.md) | Read the authenticated visitor’s employee notification email address. |
| [AuthenticatedEmployeeUserName](docs/functions/sites/AuthenticatedEmployeeUserName.md) | Read the authenticated visitor’s employee username. |
| [AuthenticatedEnterpriseID](docs/functions/sites/AuthenticatedEnterpriseID.md) | Read the authenticated visitor’s enterprise ID. |
| [AuthenticatedMemberID](docs/functions/sites/AuthenticatedMemberID.md) | Read the authenticated visitor’s member ID. |
| [AuthenticatedMemberName](docs/functions/sites/AuthenticatedMemberName.md) | Read the authenticated visitor’s member name. |
| [CloudPagesURL](docs/functions/sites/CloudPagesURL.md) | Link from email to a page with encrypted parameters. |
| [IsNullDefault](docs/functions/sites/IsNullDefault.md) | Provide a fallback when a Smart Capture field is null. |
| [LiveContentMicrositeURL](docs/functions/sites/LiveContentMicrositeURL.md) | Link a text message to a hosted live coupon. |
| [MicrositeURL](docs/functions/sites/MicrositeURL.md) | Link from a Classic email to a Classic Microsite. |
| [QueryParameter](docs/functions/sites/QueryParameter.md) | Read a named form or URL parameter on a landing page. |
| [Redirect](docs/functions/sites/Redirect.md) | Send a landing-page visitor to a fixed destination. |
| [RequestParameter](docs/functions/sites/RequestParameter.md) | Read a named form or URL parameter on a landing page. |

### Social

| Entry | Purpose |
| --- | --- |
| [GetPublishedSocialContent](docs/functions/social/GetPublishedSocialContent.md) | Retrieve a published region for a Social Forward page. |
| [GetSocialPublishURL](docs/functions/social/GetSocialPublishURL.md) | Build a Social Forward share link using a network code. |
| [GetSocialPublishURLByName](docs/functions/social/GetSocialPublishURLByName.md) | Build a Social Forward link using the network’s name and country. |

### String

| Entry | Purpose |
| --- | --- |
| [Char](docs/functions/string/Char.md) | Insert a repeated character without storing a long literal. |
| [Concat](docs/functions/string/Concat.md) | Build a readable label from multiple values. |
| [Format](docs/functions/string/Format.md) | Apply an explicit display format to a number or date. |
| [IndexOf](docs/functions/string/IndexOf.md) | Locate a separator before splitting an identifier. |
| [Length](docs/functions/string/Length.md) | Measure a reference before applying a length rule. |
| [Lowercase](docs/functions/string/Lowercase.md) | Normalize a label for consistent presentation. |
| [ProperCase](docs/functions/string/ProperCase.md) | Present a simple location name with initial capitals. |
| [RegExMatch](docs/functions/string/RegExMatch.md) | Extract the numeric portion of a structured order reference. |
| [Replace](docs/functions/string/Replace.md) | Update all occurrences of an exact marker. |
| [ReplaceList](docs/functions/string/ReplaceList.md) | Normalize several separators to one character. |
| [StringToDate](docs/functions/string/StringToDate.md) | Parse a predictable date before using date functions. |
| [StringToHex](docs/functions/string/StringToHex.md) | Inspect the encoded bytes of a short text value. |
| [Substring](docs/functions/string/Substring.md) | Extract the year portion of an ISO-style reference. |
| [Trim](docs/functions/string/Trim.md) | Remove padding around an imported value. |
| [Uppercase](docs/functions/string/Uppercase.md) | Display a short reference consistently. |

### Utilities

| Entry | Purpose |
| --- | --- |
| [AttributeValue](docs/functions/utilities/AttributeValue.md) | Read personalization data with a missing-value fallback. |
| [Domain](docs/functions/utilities/Domain.md) | Group addresses by their domain portion. |
| [Empty](docs/functions/utilities/Empty.md) | Choose a fallback for absent text. |
| [If](docs/functions/utilities/If.md) | Run a block only when its condition is met. |
| [IIf](docs/functions/utilities/IIf.md) | Select between two simple display values. |
| [IsEmailAddress](docs/functions/utilities/IsEmailAddress.md) | Check address structure before using a submitted value. |
| [IsNull](docs/functions/utilities/IsNull.md) | Distinguish an unset value from an empty string. |
| [IsPhoneNumber](docs/functions/utilities/IsPhoneNumber.md) | Check a phone string against North American numbering rules. |
| [Output](docs/functions/utilities/Output.md) | Emit a function result from a code block. |
| [OutputLine](docs/functions/utilities/OutputLine.md) | Emit a function result followed by a text newline. |
| [V](docs/functions/utilities/V.md) | Render the current value of a variable. |

## Contributing

Preserve the source inventory when editing existing entries. Add new Salesforce-only functions separately from the requested snapshot so coverage remains auditable. Update the catalog and reference together, cite official sources for behavioral changes, and run the documentation verifier. Tenant execution is a separate check: never label a static example as runtime-tested.

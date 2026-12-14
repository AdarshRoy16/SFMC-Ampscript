# Usage and troubleshooting

[README](../README.md) · [Example setup](example-setup.md)

## Blocks, variables, and parameters

Use `%%=Function(...)=%%` for an inline expression and `%%[ ... ]%%` for a statement block. Declare variables with VAR and assign with SET. Variables begin with `@`; built-ins such as `_messagecontext` are supplied by the platform. Function and variable names are generally case-insensitive, but data and matching rules can be case-sensitive.

```ampscript
%%[
VAR @subtotal, @delivery, @total
SET @subtotal = 84.5
SET @delivery = 6
SET @total = Add(@subtotal, @delivery)
]%%
Total: %%=FormatCurrency(@total, "en_US", 2)=%%
```

Parameters are positional. Reference signatures use square brackets to indicate optional arguments; do not paste the brackets into a call. To use a later optional parameter, provide earlier positions as required by the function; use a documented empty/null placeholder only where supported. Output parameters receive results through variables: passing a literal there cannot capture output.

Do not equate AMPscript functions with Excel formulas solely because their names are similar. For example, Concat joins arguments rather than an Excel cell range; Trim is not an internal-whitespace normalizer; Now is server/context-dependent. The original README is preserved as historical learning material.

## Rendering and writes

Content can execute during previews, validation, sends, and later web views. Use explicit IF blocks around side effects and check the intended context. `_messagecontext == "SEND"` is useful for email-only examples, but does not authenticate a web visitor or prevent repeat execution. `SITE` is a CloudPages context; `LANDINGPAGE` refers to legacy landing pages/Microsites. A real application needs its own identity and idempotency design.

| Task | Email | Pages / MobileConnect SMS |
| --- | --- | --- |
| Insert | InsertDE | InsertData |
| Update existing | UpdateDE | UpdateData |
| Insert or update | UpsertDE | UpsertData |
| Delete | DeleteDE | DeleteData |
| Execute saved DE filter | Unsupported | ExecuteFilter / ExecuteFilterOrderedRows |

The DE write variants do not return row counts; the Data variants do. Validate required fields, primary keys, data types, and string lengths before writes. An update with no match does not create a row. An insert with an existing primary key can fail. A non-unique search can affect several records.

UpsertData/UpsertDE have an unusual documented limitation: search-pair and upsert-pair counts must align to avoid only part of a multi-field write being applied. `columnValuePairs` counts search pairs, not all arguments. The examples deliberately use one search pair and one write pair. Follow the per-function source and test multi-field cases explicitly.

## Rowsets

Lookups returning rowsets need Row and Field to access values. Indexes start at 1. Check RowCount before accessing a row; Field’s missing-field flag does not protect an out-of-range Row call. BuildRowSetFromString has a single unnamed column addressed as `1`.

LookupRows and ordered lookup variants are bounded at 2,000 rows. RetrieveSalesforceObjects is bounded at 1,000 rows. Do not describe these as complete exports. Unordered rowsets provide no stable first record; use a unique lookup key or an ordered function with a tie-breaker. CS variants explicitly request case-sensitive matching.

## Dates and formatting

Engagement system timestamps use fixed CST (UTC−06:00), without daylight saving. Business Unit local time follows its configured timezone and can differ from both system time and recipient time. Convert deliberately once, and use ISO-style input to avoid regional parsing ambiguity. A formatted date is display text, not necessarily a safely reparsable datetime.

For Now/GetSendTime, consult the context matrix in the official source rather than assuming all calls mean the wall clock. `Now(true)` uses job start time for list/DE/manual sends and job publish time for triggered/journey sends. `GetSendTime()` represents the individual subscriber send completion; `GetSendTime(true)` uses the job start/publish value. CloudPages Now returns the current time regardless of its flag.

Date units use Y, M, D, H, MI; M is month, MI is minute. Currency/number formatting controls presentation only and does not perform currency conversion. Keep numeric values separate from localized display strings.

## Failure handling

Use IF blocks to guard divide-by-zero, absent rows, writes, and external requests; do not depend on lazy evaluation of IIf arguments. Inspect SOAP and HTTP outputs rather than treating a rendered page or a nonempty response as success. RaiseError defaults to stopping a whole job unless told to skip the current subscriber; it is not a segmentation tool.

HTTPGet’s function status is distinct from an HTTP status code. HTTPPost/HTTPPost2 return HTTP status and also populate response outputs; Salesforce’s wording around those outputs is inconsistent, so validate them against your owned endpoint. Select acceptable 2xx statuses for that endpoint rather than assuming only 200 is valid. GET caching means identical URLs in a send may reuse content.

Only evaluate trusted fragments with TreatAsContent or TreatAsContentArea. A text value containing AMPscript can become executable when passed to these functions. Output, v, Concat, and the content functions do not provide a general HTML-sanitization guarantee.

## Official language references

- [Adding AMPscript to content](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/guide/mc-ampscript-guide-language-basics-adding-to-content.html)
- [Function parameters](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/guide/mc-ampscript-guide-language-basics-parameters.html)
- [If statements](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/guide/mc-ampscript-guide-language-basics-if-statements.html)
- [Message context](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/guide/mc-ampscript-guide-language-basics-personalization-strings-message-context.html)

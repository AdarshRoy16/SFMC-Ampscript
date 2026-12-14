# Example setup

[README](../README.md) · [Usage](usage.md)

Examples target Marketing Cloud Engagement. They are instructional, not tenant-tested deployment scripts. Start in a dedicated test Business Unit with fictional contacts and records. None of the examples has been executed against your account.

## Data extensions

Create these DEs **by name** in the executing BU. Functions generally take a DE name, not a customer/external key. Shared DE access and permissions must be verified in your own BU. Do not create these tables in production merely to try a snippet.

| DE | Field | Type / constraints | Example |
| --- | --- | --- | --- |
| DemoProducts | SKU | Text(50), primary key, required | P-204 |
| DemoProducts | Name | Text(100), required | Notebook |
| DemoProducts | Category | Text(50) | Stationery |
| DemoProducts | Price | Decimal(12,2) | 18.75 |
| DemoPreferences | SubscriberKey | Text(100), primary key, required | demo-204 |
| DemoPreferences | Channel | Text(20), nullable | Email |
| DemoCoupons | Code | Text(50), primary key, required | DEMO-A204 |
| DemoCoupons | IsClaimed | Boolean, required, default false | false |
| DemoCoupons | SubscriberKey | Text(100), nullable | initially empty |
| DemoCoupons | ClaimedDate | Date, nullable, optional | initially empty |

Add a second product with a different SKU to test sorting. Create a saved DE-based filter with external key `demo-instock-filter`, selecting the demonstration product records; the ordered example sorts by Price. The filter name is illustrative and does not imply that the sample schema contains an inventory field.

For claim examples, load several unused coupon codes. `ClaimRow` can throw when none remain; `ClaimRowValue` provides an exhaustion fallback. Claims change inventory. Do not assume rendering again is a safe retry; confirm reuse, concurrency, and attribution behavior with your actual claimant keys. Only include `ClaimedDate` with exactly that name and nullable Date type if you want automatic timestamps.

## Assets and pages

- Content Builder block examples require the indicated ID, key, or full folder path. Replace the numeric IDs; you cannot choose existing asset IDs arbitrarily. Asset names, external keys, and IDs are distinct.
- Image examples require **Image** assets and a fallback image, not Image Block content. The resulting value is an `img` element, not just a URL.
- Classic Content, Portfolio, Microsites, live coupons, and Social Forward examples need those older features. Listing them for coverage does not mean your account has them. Use modern Content Builder and CloudPages equivalents where appropriate.
- Replace page ID `2048` with a published page in the proper system. Email-to-CloudPages examples pass `orderRef`; the destination retrieves it using RequestParameter or QueryParameter. A reference parameter does not authorize access to the underlying order.
- The attachment example requires enabled AMPscript attachments and a Content Builder file with key `delivery-guide-pdf`. Provision this before a test send.

## Integrations and keys

Salesforce examples require Marketing Cloud Connect, an integration user with the necessary object/field permissions, and valid test record IDs. The sample Case assumes its Origin picklist accepts Email; adjust to your org. Dynamics examples require a configured Dynamics connector, logical entity/attribute names, and permitted test records. GUIDs and Salesforce IDs in snippets are illustrative and may not resolve.

SOAP examples require objects and permissions supported by the current Engagement API. InvokeCreate/Update/Delete examples operate on the actual Subscriber record `demo-204`; InvokeExecute’s LogUnsubEvent can unsubscribe it. InvokePerform can start a provisioned test TriggeredSendDefinition. These are account changes, not output-only demonstrations.

For the symmetric round trip, create Key Management entries with external keys `demo-password` (password), `demo-salt` (salt), and `demo-iv` (IV). Supply valid material: salt is 8 bytes represented by 16 hex characters; IV is 16 bytes represented by 32 hex characters. `@null` is declared and intentionally left unset. These are references to keys, not literal secret values. Reuse of demo settings is for a functional round trip only; production key/IV management needs a separate design.

MobileConnect examples use fictional provisioned number `12345`, destination `14155550128`, and configured keywords DELIVERY/COLLECT. Replace them with a consented test contact and provisioned code. Do not use conversation-based Double Opt-In or Info Capture templates for the three conversation functions. UpsertContact does not establish opt-in.

Web Analytics examples require Salesforce Support to configure the parameter-set external key `delivery-campaign` in the Web Analytics Connector. WATP belongs inside the tracking template; the email supplies literal values through WAT.

## HTTP and web forms

`example.org` and `api.example.org` URLs are placeholders, not working application endpoints. Replace them with an owned test service that returns predictable status codes, MIME types, and response text. GET/POST functions use HTTP port 80 or HTTPS port 443. POST methods set Host and Content-Length themselves. Response encoding follows Content-Type when present; POST’s documented fallback is Windows-1252. GET account defaults can differ between older and newer accounts.

Request/header values are untrusted. Validate type, length, allowed characters, record access, and permitted destinations before using them in a write or redirect. Authenticate and protect real form submissions against cross-site requests; rendering context alone is not authorization. Encode for the output context before displaying visitor input. Do not evaluate visitor input or HTTP responses using TreatAsContent/TransformXML.

## Tenant verification checklist

1. Confirm schema, assets, feature provisioning, permissions, BU timezone, and key references.
2. Preview pure transformations with representative, missing, empty, malformed, and boundary inputs.
3. Test message-context guards in PREVIEW, VALIDATION, SEND, VAWP, and the actual page/SMS context. SEND is not a deduplication key.
4. Use a small dedicated test send for email write variants and claims. Check both rendered output and persisted records.
5. Test zero matches, multiple matches, exhausted inventory, duplicates, permission failures, and endpoint failures. Capture status/error outputs without exposing secrets or recipient data in public pages.
6. Only then adapt snippets to your application’s authorization, retry, consent, and observability rules.

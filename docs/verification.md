# Verification and known source discrepancies

[README](../README.md) · [Catalog](../data/functions.json) · [Source inventory](../data/source-index.json)

Documentation review date: **14 December 2026**. Starting repository commit: `12210bb` (the clone contained only README.md). The original README is preserved byte-for-byte under `docs/legacy/original-readme.md`; its SHA-256 and starting commit are recorded in `data/preservation.json`.

## Completeness check

The requested [AMPscript.com function index](https://ampscript.com/ampscript-functions/) contains **145 entries in 14 categories**. Every entry has a dedicated page and README index link, retaining the source spelling and category. This includes 143 functions, one statement (`If`), and one built-in variable (`_messageContext`). Coverage is against this specified snapshot, not the entire evolving Salesforce function catalog. For example, newer functions absent from the requested index were not silently added to its coverage denominator.

The inventory is stored separately from the documentation catalog. The verifier compares their category/name multisets and rejects missing, extra, duplicate, or case-colliding entries. It also verifies that the function-page set exactly matches the catalog. A supplied source HTML file is parsed again and compared independently with the stored inventory.


| Category | Entries |
| --- | ---: |
| API | 10 |
| Contacts | 1 |
| Content | 25 |
| Data Extension | 21 |
| Date Time | 8 |
| Encryption | 8 |
| HTTP | 8 |
| Math | 8 |
| Microsoft Dynamics CRM | 9 |
| Salesforce | 5 |
| Sites | 13 |
| Social | 3 |
| String | 15 |
| Utilities | 11 |

## Official-source check

Each of the 145 entries has a direct [Salesforce official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-references/mc-ampscript-references-index.html) or language-guide link. The corresponding pages were retrieved for syntax, parameters, return behavior, and restrictions; response-content SHA-256 values are recorded in the catalog for provenance. WAT/WATP share one official page; If and _messageContext use language-guide pages. Page hashes identify the retrieval, not a promise that a live page will remain byte-identical.

Explanations, scenarios, and example code were written for this repository rather than copied from AMPscript.com or Salesforce examples. Standard function names/signatures necessarily use the platform’s API vocabulary. The preserved historical README predates this work and is outside that authorship claim.

### Source discrepancies and decisions

| Entry | Issue in official material | Documentation decision |
| --- | --- | --- |
| If / _messageContext | The requested index lists these alongside functions | Label them as a statement and variable; do not invent callable signatures |
| InvokeUpdate | Rendered syntax begins with trailing parameters and omits its function name/first argument | Reconstruct the full call from the parameter table and example |
| ContentArea / ContentAreaByName | Retrieved pages do not provide a usable code-block signature | Assemble the positional signature from the parameter table |
| InvokeExecute | Prose describes an API status code; example reads the return with Row and Field; apiObject description incorrectly says delete | Describe the return as a result rowset and the action as Execute; distinguish overall output status |
| AddObjectArrayItem / SetObjectProperty | Generic string declarations do not describe nested SOAP-object usage in the examples | Explain that actual value types follow the SOAP property schema |
| Field | Parameter table labels a row as string | Describe the input as a row object, matching usage |
| Base64Decode | Syntax lists two parameters; parameter table also documents abortSendOnFail | Include the documented third argument and default failure behavior |
| BuildRowSetFromXML | Error flag’s name suggests the opposite of its prose | Preserve the documented false/true behavior and call out the naming trap; tenant verification remains required |
| ContentImageById / ContentImageByKey | Table marks the fallback required; usage calls it optional | Supply both assets in examples and document the inconsistency |
| Now | Introductory prose and flag description conflict with the context matrix | Follow the matrix: default/current clock; true uses job start/publish time; CloudPages always current |
| HTTPPost / HTTPPost2 | Response parameter prose uses status/body terminology inconsistently | Keep HTTP-status return distinct from response outputs; require validation with an owned endpoint |
| UpsertDE / UpdateDE | Troubleshooting prose discusses returning 0 despite the documented no-output contract | Preserve no return value for email DE variants; use Data variants for row-count results |
| UpsertMscrmRecord | Syntax uses numPairsForFilter while the parameter description says numPairsForRetrieve | Use numPairsForFilter consistently and explain the filter-group count |
| AuthenticatedEnterpriseID | Example calls AuthenticatedEmployeeUserName instead of the named function | Use AuthenticatedEnterpriseID() with no parameters |
| GetSocialPublishURL | First parameter description says name/string; usage requires numeric network code | Use numeric code 1 in the example, matching the network-code table |
| WATP | Shared page describes positional substitution without a standalone parameter table | Document position as the 1-based WAT substitution slot and limit the example to tracking configuration |
| GetPortfolioItem / Image | Portfolio file content differs from image HTML and image URL | Document file contents for GetPortfolioItem and a complete img element for Image |

These decisions are source interpretations, not claims of tenant-observed behavior. Unresolved platform ambiguity is identified in the relevant entry rather than concealed behind a runtime-tested label.

## Documentation checks

Run from the repository root:

```sh
python3 scripts/verify_docs.py
```

To recheck against a freshly downloaded source index:

```sh
curl -L https://ampscript.com/ampscript-functions/ -o /tmp/ampscript-source-index.html
python3 scripts/verify_docs.py --source-html /tmp/ampscript-source-index.html
```

The standard-library-only verifier checks inventory equality, duplicates, page coverage, all seven required sections, parameter-name presence, example/code delimiters, README links, internal Markdown links/anchors, official-source URLs, provenance-hash shape, and the preserved README hash. It does **not** parse or execute AMPscript, verify remote redirects, or establish behavior in every account configuration.

## Tenant execution check

**Not run.** There is no connected Marketing Cloud Engagement tenant, configured DEs/assets/keys, CRM connector, MobileConnect channel, or authenticated legacy Microsite session available in this task. The [setup guide](example-setup.md) gives prerequisites and a concrete test checklist. HTTP placeholders were not contacted, and no email, contact, CRM, coupon, or workflow mutations were executed.

This limitation matters most for integration permissions, account feature provisioning, external-service behavior, malformed-input handling, and the documented source discrepancies above. Static completeness and link checks cannot establish send safety or tenant runtime correctness.

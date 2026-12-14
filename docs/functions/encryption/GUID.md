# GUID

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Generate an identifier for a correlation record.

## Syntax

```ampscript
GUID()
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

No parameters.

## Return value

GUID string; its value changes for each call.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%=GUID()=%%
```

## Context and restrictions

Server-side Marketing Cloud Engagement processing; external compatibility and account Key Management configuration require separate testing.

## Edge cases and common errors

No parameters. Generate once and reuse the variable if multiple records must share the same ID.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-utilities/mc-ampscript-reference-utilities-guid.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

# AuthenticatedEmployeeNotificationAddress

[All functions](../../../README.md#function-index) · [Category](README.md) · [Example setup](../../example-setup.md)

Read the authenticated visitor’s employee notification email address.

## Syntax

```ampscript
AuthenticatedEmployeeNotificationAddress()
```

Square brackets denote optional arguments, not literal syntax. Optional arguments remain positional; supply preceding arguments before later ones. Repeated pairs/triples must remain balanced.

## Parameters

No parameters.

## Return value

Authenticated employee notification email address value.

## Practical example

Uses fictional values; replace referenced assets, IDs, and endpoints as described in the setup guide.

```ampscript
%%[
VAR @identity
SET @identity = AuthenticatedEmployeeNotificationAddress()
]%%
```

## Context and restrictions

Classic Microsites using Sender Authenticated Redirection only; explicitly unsupported on CloudPages.

## Edge cases and common errors

No parameters. Do not substitute query-string values as proof of identity. Without the required authenticated Microsite session, do not assume a meaningful value.

## Sources and verification

Cross-checked on 2026-12-14 against [Salesforce’s official reference](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-sites/mc-ampscript-reference-sites-authenticated-employee-notification-address.html). Included because it appears in the [requested source index](https://ampscript.com/ampscript-functions/). Explanations and examples in this entry were written for this repository. Examples have been reviewed statically; they have not been executed in a connected Marketing Cloud tenant.

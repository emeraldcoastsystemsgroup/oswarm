# Finance

Opens Finance as one application, with your money, trades, markets and world events and the work running on them.

Package `finance-experience`, version **1.0.1**, suite `ai-finance`. This page describes the [November 30 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/finance-experience/oshal-app.yaml).

## First workflow

1. Open Finance and select the money or markets view you need.
2. Review the record in its owning application; connections and trading authority remain specific to that application.

Use the application entry supplied by your installed workspace; this snapshot declares no direct static page in `ui.static`.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Finance](finance.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Intelligent Trades](trading.md), [World Intelligence](world.md), [Kalshi Prediction Markets](kalshi.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/finance-experience/README.md) for feature-specific requirements.

The manifest declares **16–64 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `application-authorization`, `experience`, `experience-roles`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/finance-experience/authorization.yaml): `member`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `application` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data. 

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

This package is **absent from the default installer catalog**. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/finance-experience/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oshal-apps/tree/850810a6ea346e57fad8e6b53be8de9c164b53fe/finance-experience/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audits/finance-experience.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/finance-experience/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/finance-experience/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

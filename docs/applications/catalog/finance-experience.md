# Finance

Opens Finance as one application, with your money, trades, markets and world events and the work running on them.

Package `finance-experience`, version **1.0.1**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance-experience/oshal-app.yaml).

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

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance-experience/README.md) for feature-specific requirements.

The manifest declares **16–64 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `application-authorization`, `experience`, `experience-roles`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance-experience/authorization.yaml): `member`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `application` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.0.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned `38f5f025` snapshot (through `1.1.2`):** catalog-bound fail-closed `GET`/`HEAD /` readiness root, strict nullish authentication and member role-closure/`<= 256` authorization catalog checks, `X-Content-Type-Options: nosniff`, and accessible `>= 44px` hand-off controls verified at `1440x900` and `412x915` (`1.1.1`); plus 30-header case-insensitive pre-read `403 caller_override_refused`, strict query allowlisting (`400`), RFC-9110 `405`/`HEAD` `Content-Length` parity, `private, no-store`/`nosniff` on experience and `/_smoke` routes, PEM/token redaction, and reduced-motion/main-landmark hand-off polish (`1.1.2`). These releases are newer than the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance-experience/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance-experience/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/finance-experience.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance-experience/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance-experience/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

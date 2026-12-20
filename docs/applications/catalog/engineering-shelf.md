# Engineering shelf

One role for the engineering applications. Assigning its Engineer role at Access gives a person Design Studio, CAD Studio, Circuit Lab, Embodied Swarm and Scan to Print together, each on the person's own work. It has no screen of its own.

Package `engineering-shelf`, version **1.0.0**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/engineering-shelf/oshal-app.yaml).

## First workflow

1. Have an administrator assign the declared Engineer composite role.
2. Open an admitted engineering application and work on your own design; this package supplies access rather than a separate editor.

Use the application entry supplied by your installed workspace; this snapshot declares no direct static page in `ui.static`.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Design Studio](design-studio.md), [CAD Studio](cad-studio.md), [Circuit Lab](circuit-lab.md), [Embodied Swarm](embodied.md), [Scan to Print](scan-to-print.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/engineering-shelf/README.md) for feature-specific requirements.

The manifest declares **16–64 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `application-authorization`, `experience-roles`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/engineering-shelf/authorization.yaml): `engineer`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `shelf` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

This package is **absent from the default installer catalog**. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.0.4`):** Hardened fail-closed shelf resource authorization (`authorizeShelfAccess`), context port checks, `HEAD`/method safety and Scan to Print summary/export role closure (`1.0.2`); plus whitespace-padded/`> 256`-char identity rejection, active-person actor verification, strict grant permission/resource matching and caller-override header refusal (`1.0.3`), plus full 38-header canonical caller-override refusal (`findCallerOverrideHeader`) across shelf routes and audit helpers, control-char rejection, and `HEAD`/`405` parity (`1.0.4`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/engineering-shelf/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/engineering-shelf/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/engineering-shelf.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/engineering-shelf/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/engineering-shelf/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

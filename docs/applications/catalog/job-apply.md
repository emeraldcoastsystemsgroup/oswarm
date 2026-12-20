# Job Apply

Choose which connected device Career and Jarvis use when applying to jobs. Lists your connected Open Swarm Orbit computers and browser workers, explains how to connect one when none are connected, and runs the job-apply submission workflow.

Package `job-apply`, version **1.2.0**, suite `ai-knowledge`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/job-apply/oshal-app.yaml).

## First workflow

1. Open Job Apply and inspect the list of connected Orbit computers and browser workers.
2. Select the intended device and run the named readiness check before using it from Career.

Open **Job Apply** (`/api/job-apply/settings`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Intelligent Career](career-hunter.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/job-apply/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.10** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.3.2`):** Browser-apply capability readiness badges (`Connected`, `Add-on needed`, `Control off`, `Offline`), friendly OS labels, missing-device recovery banner, multi-device readiness filters and read-only native `GET`/`HEAD /api/job-apply/diagnostics.json` credential-free attachment export with aggregate run-ledger counts (`1.3.0`); read-only owner-scoped `GET`/`HEAD /api/job-apply/runs/{summary,export.csv,export.json,export.md}` (zero private `confirmation_path` or tokens, leading-whitespace/NUL formula safety), `#skipToSettings`, `#deviceSearch` `Escape` reset and pure-DOM zero-`<table>` `#runsExportCard` triage (`1.3.1`); plus 47-header pre-read `403` caller-override refusals across `home-summary` and review/export routes, package-root realpath containment, RFC-9110 `405`/`HEAD` parity, PEM/credential scrubbing, Unicode formula neutralization and focus restoration (`1.3.2`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/job-apply/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/job-apply/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/job-apply.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/job-apply/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/job-apply/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

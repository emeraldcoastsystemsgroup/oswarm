# Sat Ops

Satellite fleet plane — a 3D orbit console with fleet attitude telemetry (MEKF health, wheel momentum, ADCS mode), ground tracks and pass windows from SGP4, pairwise conjunction screening, and an approval-gated command console (point / detumble / desat / safe). Sim engines only: the in-process RK4 gyrostat or the NASA 42 referee. Commands cannot leave simulation.

Package `sat-ops`, version **1.2.8**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sat-ops/oshal-app.yaml).

## First workflow

1. Load the fleet console and inspect orbit tracks, pass windows and attitude telemetry.
2. Review conjunction results or an approval-held command proposal; inspect its recorded disposition rather than assuming execution.

Open **Sat Ops** (`/api/sat/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sat-ops/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.2.5** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.3.5`):** Orbit catalog and fleet summary (`GET`/`HEAD /api/sat/catalog/summary`), formula-safe RFC 4180 CSV export (`GET`/`HEAD /api/sat/catalog/export.csv`) and Orbit catalog filter/export toolbar (`1.3.2`), native `GET`/`HEAD` Pass windows CSV and `.ics` attachment exports (`1.3.0`–`1.3.1`), strict query allowlisting and credential-free `GET`/`HEAD /api/sat/catalog/export.json` (`1.3.3`), credential-free `GET`/`HEAD /api/sat/catalog/export.md` Markdown briefs, control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), token scrubbing across catalog and pass exports, and no-match Clear recovery (`1.3.4`), plus 42-header canonical pre-read `403` caller-override refusals, `nosniff` and expanded RFC-9110 `405` hardening (`1.3.5`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sat-ops/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/sat-ops/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/sat-ops.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sat-ops/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sat-ops/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

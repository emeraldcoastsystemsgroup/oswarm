# Spaces

Turn a real space into an explorable 3D scene. Film a walkthrough (or import an iPhone/LiDAR/drone capture), walk the Gaussian splat in a WebGL viewer, get live "walk/pan" guidance while you film, and paint Wi-Fi coverage onto the map. Handheld, imported, or sim-drone capture — one 3D space.

Package `spaces`, version **0.10.4**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spaces/oshal-app.yaml).

## First workflow

1. Import a supported capture or film a walkthrough with the capture guidance.
2. Inspect the resulting scene in the WebGL viewer and compare its coverage with the original space.

Open **Spaces** (`/api/spaces/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spaces/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `spatial-mapping`, `app-dependencies`, `test-catalog`, `location`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.10.1** of this package. Its version matches this page, but matching version strings alone are not an acceptance result. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.12.0`):** Scan library search and status filter bar, `>= 44px` phone action links, and authenticated caller-scoped native CSV and JSON scan exports (`GET /api/spaces/scans/export.csv` and `export.json`, `0.11.0`), `>= 44px` capture phone touch targets (`0.10.7`), `GET`/`HEAD /api/spaces/scans/summary` and `/scans/export.md` Markdown brief alongside `HEAD` + `Content-Length` parity on `/scans/export.{csv,json}` and clickable scan status chips (`0.11.1`), 35 canonical caller-override header refusals across `/scans/*` and `/home-summary`, ASCII control-character query rejection, Unicode CSV formula neutralization, credential scrubbing, bounded 200-scan export cap, RFC-9110 `405` and `/home-summary` `HEAD` parity, explicit `download` attributes, toolbar-wide `Escape` reset, and `prefers-reduced-motion` (`0.11.2`), plus the 5-table `native: relational` `pkg_spaces` [relational PostgreSQL package store](../relational-package-store.md) metadata schema and primary-read/dual-write `pool.relational` adapter keeping binary `.ply`/`.splat` geometry on disk (`0.12.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spaces/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/spaces/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/spaces.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spaces/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spaces/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

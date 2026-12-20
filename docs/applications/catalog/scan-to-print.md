# Scan to Print

Scans and 3D-prints objects. 3D printers only; it cannot print paper documents. Photograph an object from its six sides (or film it, or import a LiDAR point cloud), enter one ruler measurement, and get a third-angle engineering drawing with overall dimensions, a watertight STL/OBJ you can rotate in the browser, and a one-click job on your own OctoPrint, Klipper/Moonraker, PrusaLink or Bambu Lab printer (sliced for that printer by a bundled OrcaSlicer engine and sent over your home network). The same printers are a swarm print service any agent or app can call, starting a print on its own only on printers where you turned auto-start on. The geometry is deterministic — silhouettes carve a voxel grid, the grid becomes the mesh and the drawing — and the same occupancy grid accepts depth and LiDAR input, so it is the building block a scanner plugs into.

Package `scan-to-print`, version **0.10.14**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/oshal-app.yaml).

## First workflow

1. Capture the object's sides or import a supported scan and enter one ruler measurement.
2. Inspect the engineering drawing and model scale before preparing a 3D-print job; this application does not print paper documents.

Open **Scan to Print** (`/api/scan-to-print/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [CAD Studio](cad-studio.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/README.md) for feature-specific requirements.

The manifest declares **64–3200 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `memory`, `test-catalog`, `app-dependencies`, `application-authorization`, `package-tools`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/authorization.yaml): `maker`, `source-editor`, `scanner`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `scan` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 6 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `scan_print_job`, `scan_print_image`, `scan_print_printer`, `scan_print_submission`, `scan_print_job_editor`, `scan_print_share_link`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.10.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.10.25`):** Owner-scoped scan catalog summary (`GET`/`HEAD /api/scan-to-print/summary`), formula-safe RFC 4180 CSV and credential-free JSON job exports (`GET`/`HEAD /api/scan-to-print/exports/jobs`) and pure-DOM Catalog export sheet (`0.10.22`), CAD-07 measurement confidence and unseen-geometry diagnostics (`0.10.21`), CAD-08 material/printer print preparation with stale-G-code refusal (`0.10.20`), worst-first joint registration residual diagnostics (`0.10.17`), deterministic job sorting (`0.10.23`), credential-free `GET`/`HEAD /api/scan-to-print/exports/jobs.md` Markdown briefs (`?format=md`), caller-override and control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), credential redaction and Clear/`Escape` triage controls (`0.10.24`), plus 29 canonical caller-override header refusals pre-read across `home-summary` and export routes, `home-summary` RFC-9110 `405` + `HEAD` parity + tile scrubbing, broadened PEM/Basic/Bearer/JWT/Slack/AWS/URL/vendor redaction, `X-Export-Count`, explicit SQL `LIMIT` caps in `job-store`, `.stp-skip-link:focus-visible`, and native `download` attributes (`0.10.25`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/scan-to-print.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scan-to-print/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

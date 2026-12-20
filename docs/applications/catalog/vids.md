# Vids Studio

Saved editable video briefs with native AI source operations, recorded clip preview and handoff to the Video editor.

Package `vids`, version **1.6.13**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/oshal-app.yaml).

## First workflow

1. Create and save a video brief, then request a supported source operation.
2. Inspect the recorded clip preview and hand it to the Video editor for timeline work.

Open **Vids Studio** (`/api/vids/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`, `package-anonymous-routes`, `package-anonymous-catalog-reads`, `application-authorization`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/authorization.yaml): `reader`, `source-editor`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `sources` (own), `legacy` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

The package declares 6 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `vids_source_projects`, `vids_source_revisions`, `vids_source_assets`, `vids_source_chunks`, `vids_source_references`, `vids_source_requests`, `vids_jobs`, `vids_artifacts`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.6.6** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned `38f5f025` snapshot (through `1.6.17`):** read-only owner-scoped Saved jobs summary (`GET /api/vids/jobs/summary`) and formula-safe CSV export (`GET /api/vids/jobs/export.csv`) with Saved jobs filter and export toolbar (`1.6.14`), strict query allowlist and array rejection, deterministic job sorting, credential-free JSON export (`GET`/`HEAD /api/vids/jobs/export.json`) and explicit `HEAD` handlers with `private, no-store` (`1.6.15`), pure-DOM Saved jobs rendering, clickable status filter chips, Clear/`Escape` triage, caller-override header refusals, method-guard parity and owner-scoped Markdown brief export (`GET`/`HEAD /api/vids/jobs/export.md`, `1.6.16`), plus 29 canonical caller-override header refusals pre-read across `home-summary` and export routes, RFC-9110 `405` + `HEAD` parity on `home-summary`, NBSP/ZWSP/BOM/NUL CSV formula neutralization, credential scrubbing across CSV/JSON/Markdown exports, `X-Export-Count`, and explicit `LIMIT 1` on owner-scoped job control lookups (`1.6.17`). These releases are newer than the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/vids.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/vids/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

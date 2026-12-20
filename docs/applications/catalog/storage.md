# Storage

Your storage hub: choose where Open Swarm saves generated code vs files (GitHub / Dropbox / Open Swarm local), upload files to your connected cloud storage (Dropbox, Google Drive, OneDrive, GitHub, or Open Swarm local), and browse your files. Generators (e.g. Presentations) save to the target you set here.

Package `storage`, version **1.4.5**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/storage/oshal-app.yaml).

## First workflow

1. Open Storage Settings and choose the destination for generated files and code.
2. Upload a small file in Files, then verify it at the selected local or connected cloud destination.

Open **Storage Settings** (`/api/storage`), **Files** (`/api/files`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `dropbox`, `github`, `google-drive`, `microsoft` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/storage/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `storage`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `api.github.com`, `api.dropboxapi.com`, `*.dropboxusercontent.com`, `www.googleapis.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.2** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.4.10`):** read-only local files summary and formula-safe CSV export (`GET /api/storage/local/summary`, `GET /api/storage/local/export.csv`) with a DOM-only local files inspector card (`1.4.7`), native `GET`/`HEAD` local JSON (`/api/storage/local/export.json`) and notes Markdown (`/api/storage/local/notes/export.md`) attachments with skip-to-content link and pure-DOM clickable category filters (`1.4.8`), RFC-9110 `405` (`Allow: GET, HEAD`) parity and pure-DOM Clear/`Escape` filter and note-preview resets (`1.4.9`), plus 16 canonical caller-override header refusals, explicit bounded SQL `LIMIT` caps (`home-summary` `LIMIT 1`, `connectedProviders` `LIMIT 64`) and `MAX_INVENTORY_FILES = 1000`, NBSP/ZWSP/BOM/NUL CSV formula neutralization and credential scrubbing, `GET`/`HEAD /api/storage/local/export.md` with `X-Export-Count`, and query-synced **Brief (.md)** (`#export-local-md`) with explicit `download` attributes (`1.4.10`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/storage/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/storage/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/storage.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/storage/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/storage/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

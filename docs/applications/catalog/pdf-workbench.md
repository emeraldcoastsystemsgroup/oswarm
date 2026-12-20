# PDF Workbench

Select and edit actual PDF text, images and shapes in a shared document workspace. Owned source assets, page organization, forms, annotations, history and native PDF exports.

Package `pdf-workbench`, version **0.4.8**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/oshal-app.yaml).

## First workflow

1. Open a PDF and select an actual text, image or shape object.
2. Edit a property or organize a page, save and inspect the native PDF export and revision history.

Open **PDF workbench** (`/api/pdf-workbench/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/README.md) for feature-specific requirements.

The manifest declares **32–768 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `application-authorization`, `test-catalog`, `app-dependencies`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/authorization.yaml): `viewer`, `reader`, `creator`, `editor`, `exporter`, `ocr`, `administrator`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `documents` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 6 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `pdf_blobs`, `pdf_chunks`, `pdf_sources`, `pdf_documents`, `pdf_revisions`, `pdf_revision_sources`, `pdf_requests`, `pdf_jobs` (see migrations for the rest). It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.4.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `0.4.13`):** enhanced Page Organization with drag-and-drop and touch Move-to page reordering, Rotate left 90° (270° CCW) alongside Rotate right 90° (90° CW), and selective positional source-page insertion (`0.4.10`), full-document interactive text search (`GET /documents/:document/search` and `pdf-search-text` tool) and formula-safe RFC 4180 annotations CSV export (`0.4.11`), owner-scoped annotations summary (`GET /documents/:document/annotations/summary`), credential-free `GET`/`HEAD` `annotations.json` export, clickable Annotations kind/text filter chips, and keyboard `.skip-link` polish (`0.4.12`), plus 16 canonical caller-override header refusals pre-read, allowlisted/control-char query checks, RFC 9110 `405` guards, explicit bounded SQL `LIMIT` caps, NBSP/ZWSP/BOM/NUL CSV formula neutralization, secret scrubbing, `HEAD /annotations/summary`, `GET`/`HEAD /annotations.md`, and pure-DOM Export annotations (`.md`) + Clear/`Escape` filter reset (`0.4.13`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/pdf-workbench.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pdf-workbench/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

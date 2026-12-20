# Publishing Studio

Original-owned bounded English print and animated layouts, starter templates, linked stories, styles, masters, subject cutouts, comments, social scheduling and native Typst PDF/PNG/MP4 output.

Package `publishing-studio`, version **0.5.18**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/oshal-app.yaml).

## First workflow

1. Choose a layout template and add a linked story or owned image.
2. Edit styles or masters, inspect the layout and export PDF, PNG or a supported animated result.

Open **Publishing Studio** (`/api/publishing-studio/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Create](create.md) |
| Optional connectors | `twitter`, `linkedin` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/README.md) for feature-specific requirements.

The manifest declares **384–1536 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `application-authorization`, `test-catalog`, `app-dependencies`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `api.twitter.com`, `api.linkedin.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/authorization.yaml): `viewer`, `reader`, `creator`, `editor`, `exporter`, `administrator`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `documents` (own), `assets` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 4 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `publishing_documents`, `publishing_revisions`, `publishing_blobs`, `publishing_chunks`, `publishing_assets`, `publishing_references`, `publishing_requests`, `publishing_jobs` (see migrations for the rest). It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.5.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.5.23`):** inline in-frame rich text editing with per-selection Bold/Italic/character-style and per-paragraph style formatting plus creative-suite desktop skin (`0.5.20`), page-scoped and object-scoped editing operations (`add-page`, `remove-page`, `add-object`, `remove-object`) avoiding full layout-replacement payloads (`0.5.21`), owner-scoped `GET`/`HEAD /catalog/summary`, `/catalog/export.csv` and `/catalog/export.json` (`47/256` HTTP bindings), strict query allowlists, deterministic sorting and pure-DOM `#pub-catalog-bar` chips/`Escape`/Clear UI (`0.5.22`), plus explicit SQL `LIMIT` caps across publication/history/asset/job/comment/social queries, 29 canonical pre-read caller-override header refusals, `GET`/`HEAD /catalog/export.md` (`publishing-documents.md`), and `HEAD /home-summary` parity (`0.5.23`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/publishing-studio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/publishing-studio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

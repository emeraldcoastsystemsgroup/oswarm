# Audio Studio

Multitrack audio workstation, stem isolation, DSP effects, dynamic mixing, and mastering with Jarvis and concierge voice assistant.

Package `audio`, version **1.2.7**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/oshal-app.yaml).

## First workflow

1. Create a short multitrack project and import owned audio.
2. Adjust an effect or mix setting, save and reopen the project, then listen to the exported result.

Open **Audio Studio** (`/api/audio/ui`), **Audio Editor** (`/api/audio/editor/ui`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `storage`, `app-dependencies`, `test-catalog`, `application-authorization`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/authorization.yaml): `viewer`, `reader`, `producer`, `creator`, `editor`, `exporter`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `studio` (own), `editor` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 2 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `audio_blobs`, `audio_projects`, `audio_revisions`, `audio_stems`, `audio_mixdowns`, `audio_audit_log`. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.2.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.4.0`):** Rendered masters vault, saved-session filter, DOM-only table hardening, and authorized read-only native mix-sheet/mixdowns/report exports (`1.3.0`), studio mastering summary (`GET`/`HEAD /editor/catalog/summary`), sessions catalog JSON attachment export (`GET`/`HEAD /editor/catalog/export.json`), and HTTP `HEAD` parity across all project export endpoints (`1.3.1`), formula-safe RFC 4180 CSV (`/editor/catalog/export.csv`) and credential-free Markdown (`/editor/catalog/export.md`) saved-sessions catalog exports, RFC-9110 `405` (`Allow: GET, HEAD`) parity, zero-`innerHTML` track rendering, Clear/`Escape` session and format filter resets, and keyboard skip-link navigation (`1.3.2`), explicit SQL `LIMIT` caps across project/stem/mixdown queries and expanded caller-override header/credential-scrubbing hardening (`1.3.3`), plus the 6-table `native: relational` `pkg_audio` [relational PostgreSQL package store](../relational-package-store.md) schema and primary-read/dual-write `pool.relational` repository wiring keeping raw WAV/MP3 media in `BlobStore` on disk (`1.4.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/audio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

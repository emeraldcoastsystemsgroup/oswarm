# Portrait Studio

Turn your own photo of a person or a pet into a portrait worth framing: a professional headshot, a character portrait with the face in a themed costume and scene, or one group scene with every face from a single photo. It keeps your original photos and saved projects, where you can edit each face crop and the generation settings, and hands finished portraits to the image editor.

Package `portrait-studio`, version **1.17.15**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/oshal-app.yaml).

## First workflow

1. Choose a portrait style and upload a photo you are entitled to use.
2. Review the generated portrait and its face preservation before exporting; group portraits begin with the single group photo.

Open **Portrait Studio** (`/api/portrait-studio/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Create](create.md) |
| Optional connectors | `google`, `microsoft` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `media-generation`, `tool-registry`, `test-catalog`, `application-authorization`, `authenticated-artifacts`, `app-dependencies`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/authorization.yaml): `viewer`, `reader`, `creator`, `editor`, `deleter`, `exporter`, `mailer`, `artist`, `manager`, `source-editor`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `portraits` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 5 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `ps_portraits`, `portrait_source_projects`, `portrait_source_revisions`, `portrait_source_assets`, `portrait_source_chunks`, `portrait_source_references`, `portrait_source_requests`. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.17.6** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.18.3`):** client-side gallery search, mode and status filters, honest status summary, and read-only native CSV/JSON attachment exports (`1.18.0`), `GET`/`HEAD /gallery/summary` and `HEAD` export parity, fail-closed sort parameter (`newest`, `oldest`, `title`, `cost_desc`), and per-mode gallery summary breakdown (`1.18.1`), clickable mode/status filter chips (`1.18.2`), plus 19 canonical caller-override header refusals (`400`, zero SQL), control-character query rejection, unicode CSV formula neutralization, credential scrubbing, RFC-9110 `405`, credential-free `GET`/`HEAD /gallery/export.md` (`#galleryExportMd`), explicit `download` attributes, full-toolbar `Escape` reset, and `prefers-reduced-motion` (`1.18.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/portrait-studio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/portrait-studio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

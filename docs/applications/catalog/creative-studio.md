# Creative Studio

Edit and save story briefs and selectable storyboard scenes, with revision history, an AI partner and real editing handoffs.

Package `creative-studio`, version **1.5.3**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/oshal-app.yaml).

## First workflow

1. Save a story brief and create selectable storyboard scenes.
2. Revise a scene, inspect its history and hand the selected source to the appropriate editing application.

Open **Creative Studio** (`/api/creative-studio/review`), **Video Studio** (`/api/video/ui`), **Portrait Studio** (`/api/portrait-studio/app`), **LoRA Studio** (`/api/lora/ui`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Video Studio](video.md), [Portrait Studio](portrait-studio.md), [LoRA Studio](lora.md), [Vids Studio](vids.md), [Create](create.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`, `application-authorization`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/authorization.yaml): `reader`, `source-editor`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `sources` (own), `legacy` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 6 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `story_source_projects`, `story_source_revisions`, `story_source_assets`, `story_source_chunks`, `story_source_references`, `story_source_requests`, `story_source_comments`, `story_source_builds` (see migrations for the rest). It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.5.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.5.9`):** pre-render scene review and approval (`reviewBeforeRender` / `creative_approve_story`) plus voice, captions, music and language controls (`1.5.6`), opening a completed story as an editable Video Studio project (`1.5.7`), owner-scoped Saved source projects summary (`GET /api/creative-studio/source-projects/summary` + `creative-studio-source-summary` tool) with native `GET`/`HEAD` JSON, formula-safe CSV and Markdown storyboard brief exports and pure-DOM aspect-ratio filter chips (`1.5.8`), plus 35 canonical caller-override header refusals across `/source-projects/*`, `/stories/*`, and `/home-summary`, array/control-character query rejection, Unicode/BOM/NUL CSV formula neutralization, credential scrubbing, `HEAD` `Content-Length` parity and RFC-9110 `405`, SQL `LIMIT 64` caps, explicit `download` filenames, toolbar-wide `Escape` reset, and `prefers-reduced-motion` (`1.5.9`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/creative-studio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/creative-studio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

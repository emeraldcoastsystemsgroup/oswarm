# Brand Graphics

Edit and save brand briefs with an AI partner, render motion clips in your brand kit or the Open Swarm look, preview and download MP4s, and hand source into document and video editing.

Package `brand-graphics`, version **1.4.6**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/oshal-app.yaml).

## First workflow

1. Write and save a brand brief, then select the brand kit or Open Swarm look.
2. Render a short motion clip, inspect the preview and download the MP4 or hand its source to an editor.

Open **Brand Graphics** (`/api/brand-graphics/review`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Vids Studio](vids.md), [Create](create.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `application-authorization`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/authorization.yaml): `reader`, `source-editor`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `sources` (own), `legacy` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

**Newer server shipments queued for the next public catalog cut (through `1.4.11`):** kinetic slide-up card entrances, stepped storyboard progress accent bar and single-scene opening/closing callout motion in the local FFmpeg renderer (`1.4.9`), owner-scoped render summary (`GET`/`HEAD /api/brand-graphics/render-summary`), formula-safe CSV and credential-free JSON exports (`/api/brand-graphics/render-export?format=csv|json`), and a pure-DOM Recorded work filter/export toolbar (`1.4.10`), plus credential-free Markdown render brief export (`GET`/`HEAD /api/brand-graphics/render-export?format=md`), 15 canonical caller-override header refusals (`400`, pre-read), strict query allowlist/array/control-character rejection, guarded RFC 9110 `405`, explicit UTF-8 `Content-Length` & `HEAD` parity, bounded `MAX_EXPORT_RENDERS = 100`, NUL/NBSP/ZWSP/BOM CSV formula neutralization, and token/user-subject scrubbing (`1.4.11`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares 2 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `brand_source_projects`, `brand_source_revisions`, `brand_source_assets`, `brand_source_chunks`, `brand_source_references`, `brand_source_requests`. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/brand-graphics.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/brand-graphics/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

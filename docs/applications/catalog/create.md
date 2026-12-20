# Create

Generate a picture from a sentence, or draw one in editable layers. Create is also the front door to the studios you already have: a single home page that shows what you were working on and one tap to pick up where you left off in each. The studios do their own work, not Create: AI Office makes decks, documents and workbooks, Portrait Studio portraits from your photos, Video Studio short videos, Creative Studio story episodes, LoRA Studio LoRA characters, Scan to Print 3D scans and Brand Graphics brand intro clips.

Package `create`, version **1.20.11**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/oshal-app.yaml).

## First workflow

1. Open Home, choose Image editor and create an image from a prompt or editable layers.
2. Select and change a layer, save the project and reopen it; inspect an export or return to another installed studio from Home.

Open **Home** (`/api/create/home`), **Brand Kit** (`/api/create/brand`), **Image editor** (`/api/create/editor`), **AI Office** (`/api/presentations/editor/app`), **Portrait** (`/api/portrait-studio/app`), **Video** (`/api/video/editor`); see the manifest for all 17 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [AI Office](presentations.md), [Portrait Studio](portrait-studio.md), [Video Studio](video.md), [LoRA Studio](lora.md), [Vids Studio](vids.md), [Creative Studio](creative-studio.md), [Scan to Print](scan-to-print.md), [Brand Graphics](brand-graphics.md), [Motion Studio](motion-studio.md), [Publishing Studio](publishing-studio.md), [PDF Workbench](pdf-workbench.md), [Scene Studio](scene-studio.md), [CAD Studio](cad-studio.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/README.md) for feature-specific requirements.

The manifest declares **32–512 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `application-authorization`, `authenticated-artifacts`, `app-dependencies`, `media-generation`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/authorization.yaml): `viewer`, `reader`, `creator`, `editor`, `exporter`, `generator`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `projects` (own), `brand` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 9 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `create_projects`, `create_project_revisions`, `create_project_assets`, `create_project_revision_assets`, `create_brand_kits`, `create_region_edits`, `create_native_images`, `create_native_image_parts` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.20.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.20.38` — `29/29 = 100%` Create tool parity):** non-destructive Spot Heal and Clone Stamp retouching, Skew / 4-corner Perspective / Warp layer transforms, one-action non-destructive background removal, Tap Select (magic wand) and Select subject with geometric selections-as-a-tool synced to owner-scoped active regions, PDF 1.4, layered 8-bit RGB Photoshop PSD v1 and WebP exports with scale/quality controls, an owner-scoped custom fonts library with `FORCE ROW LEVEL SECURITY` (`1.20.31`), touch pinch-to-zoom, two-finger pan and `412px` phone pass (`1.20.32`), approval-held generative region editing (`1.20.33`), generative canvas expansion and text-to-image cost disclosure (`1.20.34`), curated CC0 1.0 Public Domain stock images with persisted per-asset attribution (`1.20.35`), consent-gated owner-only visual readability and layout inspection (`1.20.36`), owner-scoped project catalog summary and CSV/JSON/Markdown exports (`GET`/`HEAD /api/create/catalog/summary` and `/catalog/export.{csv,json,md}`) with pure-DOM project dialog search/sort/chips and skip-link keyboard navigation (`1.20.37`), plus 36 canonical caller-override header refusals, ASCII control-character query rejection, Unicode CSV formula neutralization and credential scrubbing, RFC-9110 `405` (`Allow: GET, HEAD`), explicit SQL `LIMIT 64` caps on font reads, explicit `download` attributes, and toolbar-wide `Escape` reset (`1.20.38`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/create.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/create/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

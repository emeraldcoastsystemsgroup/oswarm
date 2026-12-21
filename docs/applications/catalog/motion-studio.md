# Motion Studio

Edit saved motion compositions with selectable layers, video and audio clips, motion blur, native properties, inline captions, keyframes, masks and photos.

Package `motion-studio`, version **0.4.18**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/oshal-app.yaml).

## First workflow

1. Create a motion composition and add a layer, caption or owned media clip.
2. Change a native property or keyframe, save and reopen the composition, then inspect a rendered result.

Open **Motion editor** (`/api/motion-studio/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/README.md) for feature-specific requirements.

The manifest declares **32–1024 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `application-authorization`, `test-catalog`, `app-dependencies`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/authorization.yaml): `viewer`, `reader`, `creator`, `editor`, `exporter`, `administrator`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `projects` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 4 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `motion_blob_epochs`, `motion_projects`, `motion_assets`, `motion_revisions`, `motion_revision_assets`, `motion_requests`, `motion_media_assets`, `motion_revision_media_assets`. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.4.2** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `0.5.0`):** six dedicated labelled on-screen EffectCraft control areas for blend mode, track matte, text animation presets, composition/layer markers, layer styles and null layers (`0.4.23`), owner-scoped composition catalog summary and native `GET`/`HEAD` CSV/JSON attachment exports (`0.4.24`), owner-scoped Markdown brief export (`GET`/`HEAD /catalog/export.md`) and pure-DOM quick sort chips (`0.4.25`), 16 canonical caller-override header refusals pre-read with `private, no-store` + `nosniff`, control-char query rejection, RFC 9110 `405` guards, `MAX_CATALOG_EXPORT` cap, NBSP/ZWSP/BOM/NUL CSV safety & URL/key scrubbing, `X-Export-Count` parity, pure-DOM `#catalogClear` + `Escape` reset, and `prefers-reduced-motion` support (`0.4.26`), plus the 11-table `native: relational` `pkg_motion_studio` [relational PostgreSQL package store](../relational-package-store.md) metadata schema and `pool.relational` projection across composition headers, revisions, asset metadata, idempotent request receipts, render jobs, and bundle/value transfers while keeping binary footage and rendered outputs on disk (`0.5.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/motion-studio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/motion-studio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

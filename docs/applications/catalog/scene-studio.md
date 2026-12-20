# Scene Studio

Edit Blender objects, materials and keyframes, and Godot scene-node transforms, within saved native projects.

Package `scene-studio`, version **0.4.13**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/oshal-app.yaml).

## First workflow

1. Create or open a saved Blender or Godot project in Scene Studio.
2. Edit an object's material/keyframe or a node transform, then inspect the rebuilt saved project; Orbit control of a separate desktop Blender is a different workflow.

Open **Scene Studio** (`/api/scene-studio/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/README.md) for feature-specific requirements.

The manifest declares **600–6400 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`, `application-authorization`, `package-tools`, `experience-roles`, `intent.run`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/authorization.yaml): `creator`, `editor`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `scene` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `scene_project`, `scene_revision`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.4.4** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned `38f5f025` snapshot (through `0.5.3`):** self-contained color glTF 2.0 / GLB 3-D PBR viewer with orbit, pan, zoom, Reset view and Wireframe toggle alongside project/script/revision filters and native CSV/JSON revision exports (`0.5.0`), owner-scoped portfolio catalog summary and `GET`/`HEAD` CSV/JSON attachment exports (`/catalog/summary`, `/catalog/export.csv`, `/catalog/export.json`) with `HEAD` and `Cache-Control: private, no-store` parity on project exports (`0.5.1`), pure-DOM portfolio kind filter chips, Clear/`Escape` triage across Projects, Files and History, caller-override header refusals, method-guard parity and owner-scoped Markdown portfolio and project brief exports (`GET`/`HEAD` `/catalog/export.md` and `/projects/:projectId/brief.md`, `0.5.2`), plus 29 canonical caller-override header refusals pre-read across `home-summary` and export routes, `home-summary` RFC-9110 `405` + `HEAD` parity + tile scrubbing, NBSP/ZWSP/BOM/NUL CSV formula neutralization, PEM/Basic/Bearer/JWT/Slack/AWS/URL/vendor scrubbing across all exports, `X-Export-Count`, explicit SQL `LIMIT` caps in `project-store`, and `@media (prefers-reduced-motion: reduce)` (`0.5.3`). These releases are newer than the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/scene-studio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

The saved native project editor and Orbit control of an already-open desktop application have separate capabilities and release evidence. This page does not certify desktop Blender hotkeys or sidecar control.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/scene-studio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

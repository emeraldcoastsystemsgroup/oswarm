# Video Studio

Edit video clips, captions, audio and transforms on a saved timeline; export real video and bring generated clips into the editor.

Package `video`, version **1.14.18**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/oshal-app.yaml).

## First workflow

1. Create a timeline with a short owned video clip and audio track.
2. Adjust a clip or caption, save and reopen the timeline, then inspect a rendered export.

Open **Video editor** (`/api/video/editor`), **Video Studio** (`/api/video/ui`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Create](create.md), [Motion Studio](motion-studio.md), [Vids Studio](vids.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `media-generation`, `storage`, `app-dependencies`, `test-catalog`, `authenticated-artifacts`, `application-authorization`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/authorization.yaml): `viewer`, `reader`, `producer`, `showrunner`, `creator`, `editor`, `exporter`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `studio` (own), `editor` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

The package declares 8 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `video_series`, `video_episodes`, `video_pump_shows`, `video_pump_runs`, `video_edit_projects`, `video_edit_revisions`, `video_edit_assets`, `video_edit_revision_assets` (see migrations for the rest). It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.14.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.14.24`):** in-place title and caption styling (words, `sans`/`serif`/`mono` font family, hex color and background box in live preview and FFmpeg export, `1.14.21`), full SubRip (`.srt`) caption import and native `GET`/`HEAD` `.srt` attachment download (`1.14.22`), owner-scoped project catalog summary and credential-free JSON/Markdown brief exports (`GET`/`HEAD /api/video/editor/catalog/summary`, `/export.json`, `/export.md`) with caller-override refusal, token scrubbing, skip-to-timeline link, and pure-DOM project filter/sort/export controls (`1.14.23`), plus 29 canonical caller-override header refusals pre-read/pre-admit across `home-summary` and catalog routes, RFC-9110 `405` + `HEAD` parity, unicode formula-safe CSV helper, expanded PEM/Basic/Bearer/Slack/AWS/vendor/JWT scrubbing, `X-Export-Count`, Clear/`Escape` focus return, native `download` attributes, `.video-skip-link:focus-visible`, and `prefers-reduced-motion` (`1.14.24`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/video.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/video/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

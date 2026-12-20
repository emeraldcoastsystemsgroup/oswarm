# Kid Lens

Upload your YouTube Takeout watch history for each child in your household (up to 8 profiles) and get a parent-friendly brief on what each kid is into — top interests, what the unfamiliar channels actually are, gift ideas, and conversation openers. Read-only; nothing is posted or sent.

Package `youtube-kids`, version **1.4.2**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/youtube-kids/oshal-app.yaml).

## First workflow

1. Create a child profile and upload that child's YouTube Takeout watch history.
2. Read the interests and channel explanations in the parent brief; keep different children's imports in their own profiles.

Open **Kid Lens** (`/api/youtube-kids/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/youtube-kids/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `memory`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

**Newer server shipments queued for the next public catalog cut (through `1.4.8`):** owner-scoped per-child top-channel explorer (`GET /api/youtube-kids/channels`) with strict child-privacy headers (`private, no-store`, `nosniff`, `no-referrer`, `noindex`) across formula-safe CSV, credential-free JSON and Markdown parent-brief exports (`1.4.4`–`1.4.5`), per-child channels summary (`GET`/`HEAD /api/youtube-kids/channels/summary`), pure-DOM summary strip, and clickable minimum-watch filter chips (`1.4.6`), credential-free per-child channels Markdown brief exports (`GET`/`HEAD /api/youtube-kids/channels/export.md`), RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and Clear/`Escape` reduced-motion accessibility (`1.4.7`), plus explicit SQL `LIMIT 1`/`LIMIT 16` caps in `youtube-children-store`, 34 canonical caller-override header refusals with `HEAD` `Content-Length` parity across `/channels/*`, `/brief/export.md`, `/status`, `/children`, and `/home-summary`, RFC-9110 `405` and child-privacy headers on `/status`, `/review`, and `/home-summary`, ZWNJ/ZWJ formula and provider-key scrubbing, and explicit `download` attributes with `>= 44x44px` controls (`1.4.8`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/youtube-kids/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `is`, `oshal_youtube_activity`, `oshal_youtube_children`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/youtube-kids/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/youtube-kids/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/youtube-kids.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/youtube-kids/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/youtube-kids/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

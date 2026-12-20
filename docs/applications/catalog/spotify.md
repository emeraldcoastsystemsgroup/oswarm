# Spotify

AI music concierge — search your Spotify, see what's playing and your playlists, get recommendations from your taste, and build playlists on your account. Playback opens in your own Spotify app.

Package `spotify`, version **1.1.10**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spotify/oshal-app.yaml).

## First workflow

1. Connect your own Spotify account and open Music.
2. Inspect your playlists or ask for a recommendation, then open playback in your Spotify application.

Open **Music** (`/api/spotify/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | `spotify` |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spotify/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `api.spotify.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spotify/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `spotify_profile`, `spotify_conversations`, `spotify_messages`, `spotify_feedback`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.8** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.2.3`):** live playlist filtering, an inline music taste profile editor and viewer, single-assistant frame alignment (`1.1.11`), read-only native CSV/JSON exports (`1.2.0`), owner-scoped library summary (`GET`/`HEAD /api/spotify/export/summary`), filtered Top Tracks CSV (`GET`/`HEAD /api/spotify/export/top-tracks.csv`) and offline-capable Taste Notes CSV (`1.2.1`), offline-capable library Markdown and Taste Notes JSON/Markdown briefs (`GET`/`HEAD /api/spotify/export/library.md`, `/export/notes.json`, `/export/notes.md`), RFC-9110 `405` (`Allow: GET, HEAD`), and 100% pure-DOM explicit-mode track chips, taste category chips, and `Clear`/`Escape` triage controls (`1.2.2`), plus 26 canonical caller-override header refusals pre-read across `/export/*`, `/profile`, `/notes` and `/home-summary`, `LIMIT 1` profile reads, RFC 9110 `405` + `HEAD` parity on `/home-summary`, `X-Export-Count`, NBSP/ZWSP/BOM/NUL CSV formula neutralization, PEM/Basic/Slack/vendor/JWT scrubbing, native `download` attributes, and full `prefers-reduced-motion` rules (`1.2.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spotify/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/spotify/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/spotify.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spotify/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/spotify/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

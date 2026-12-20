# Dungeon Master

Play D&D with an AI Dungeon Master on a cinematic shared board: claimed heroes and visible AI companions follow an explicit move, action, target, dice, result, and advance loop with natural narration, saved characters, multiplayer join codes, playback, and rewind. Open SRD 5.1 (CC-BY).

Package `dnd`, version **0.22.14**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dnd/oshal-app.yaml).

## First workflow

1. Start or join a table, claim a hero and inspect the shared board.
2. Make a move, choose an action and target, roll and inspect the result before advancing the turn.

Open **The Table** (`/api/dnd/table`), **TV Mode** (`/api/dnd/table?mode=tv`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dnd/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `tool-registry`, `voice`, `media-generation`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. The package declares 6 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dnd/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `dnd_campaigns`, `dnd_encounters`, `dnd_characters`, `dnd_archive`, `dnd_players`, `dnd_snapshots`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.22.4** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `0.23.2`):** `>= 44px` phone touch targets across My Games lobby controls (`0.22.15`), My Characters live search and class filtering plus authenticated owner-scoped read-only native roster exports (`characters/export.csv` and `characters/export.json`) (`0.23.0`), plus pure-DOM My Characters class chips, Clear/`Escape` filter reset, keyboard skip-link and `:focus-visible` navigation, leading-whitespace/NUL CSV formula neutralization, caller-override header rejection (`400`), and owner-scoped `GET`/`HEAD` roster summary (`characters/summary`) and credential-free Markdown brief export (`characters/export.md`, `0.23.1`), plus 18-header caller-override refusal across `/characters/*`, `/replay-export`, and `/home-summary`, explicit SQL `LIMIT` caps (`100` campaigns / `200` characters / `32` seats / `64` sheets / `2000` archive), RFC-9110 `405` + `X-Export-Count` + `HEAD` parity, NBSP/ZWSP/BOM/NUL CSV formula safety, provider-key/URL/password scrubbing, and `Escape` resets on class filter controls (`0.23.2`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dnd/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/dnd/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/dnd.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dnd/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dnd/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

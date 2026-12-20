# Game Show

AI game night that plays like the real TV show. Press a show to play against computer players right away, or host for friends: everyone joins from their phone and takes a podium — shown as their own camera, an avatar, or just a name, their call — and the AI host runs the whole broadcast: a survey generated on the fly, a buzzer race to answer, strikes and steals, a contestant interview you actually answer, and cutaway shots (team huddle, audience pan, celebration) on the big screen. Watch on a TV and buzz on your phone — say your answer out loud on the clicker — or play the whole studio in ONE browser window with the rehearsal view. Four shows ship on the one modular engine: Family Feud (with Fast Money), Jeopardy (with Double Jeopardy), Wheel of Fortune, and Whammy; the host can also play their OWN questions, no AI required.

Package `game-show`, version **0.13.3**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/game-show/oshal-app.yaml).

## First workflow

1. Choose a show and start against computer players, or create a hosted game.
2. For a hosted game, join from a phone and take a podium; inspect the host desk and big screen before starting a round.

Open **Play** (`/api/game-show/stage`), **Big Screen** (`/api/game-show/stage?view=tv`), **Clicker** (`/api/game-show/stage?view=clicker`), **Host Desk** (`/api/game-show/stage?view=host`), **How to Play** (`/api/game-show/stage?view=help`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/game-show/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `tool-registry`, `voice`, `media-generation`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/game-show/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `gameshow_rooms`, `gameshow_state`, `gameshow_seats`, `gameshow_events`, `gameshow_presence`, `gameshow_podiums`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.13.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `0.14.3`):** Hall of Fame live show filter, contestant search and authenticated caller-scoped native standings CSV/JSON exports (`GET /leaderboard/export.csv`, `GET /leaderboard/export.json`, `0.14.0`), `GET`/`HEAD /leaderboard/summary` with per-show stats and clickable Hall of Fame show chips (`#fameShowChips`, `0.14.1`), credential-free Markdown standings export (`GET`/`HEAD /leaderboard/export.md`), control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), and `Clear`/`Escape` triage controls (`0.14.2`), plus 29 canonical pre-read caller-override header refusals across `home-summary` and Hall of Fame routes, `home-summary` `405`/`HEAD` parity and credential scrubbing, `X-Export-Count`, Unicode/BOM/NUL CSV formula neutralization, explicit SQL `LIMIT` caps in `room-service.js`, and explicit `download` filename attributes on Hall of Fame export links (`0.14.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/game-show/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/game-show/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/game-show.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/game-show/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/game-show/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

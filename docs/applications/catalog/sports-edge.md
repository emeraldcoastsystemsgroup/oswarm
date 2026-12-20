# Sports Edge

Follow a team and really know its next game. The odds maker builds a line from the ground up - Elo and schedule-adjusted power ratings from the season tape, a two-sided offence-versus-defence unit matchup, both injury reports weighted by each player's real share of team production, plus rest and travel - and measures it against the book's moneyline and spread. Every call is registered before kickoff and graded on closing-line value, so the model has to beat the market before it is allowed to stake anything. No order path. Fantasy leagues moved to their own app, Fantasy Football, grouped with this one as Intelligent Sports.

Package `sports-edge`, version **0.12.6**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sports-edge/oshal-app.yaml).

## First workflow

1. Select a team and inspect its next game's inputs, injuries and matchup.
2. Compare the built line with the displayed market and read its explanation; the analysis is not a placed wager.

Open **Sports Edge** (`/api/sports-edge/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Fantasy Football](fantasy-football.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sports-edge/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `site.api.espn.com`, `sports.core.api.espn.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 6 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sports-edge/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `sports_followed_teams`, `sports_ratings_cache`, `sports_previews`, `sports_settings`, `sports_predictions`, `sports_fantasy_leagues`, `sports_fantasy_projections`, `sports_fantasy_calls` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.12.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.12.13`):** Followed-team watchlist filtering and native CSV/JSON exports (`GET /api/sports-edge/follow/export.{csv,json}`), upcoming Games slate league/search filter and native prediction ledger JSON download (`0.12.10`), Brier skill calibration diagnostics, ledger filters and formula-safe scorecard/ledger CSV exports (`0.12.9`), filtered slate summary and `GET`/`HEAD` CSV/JSON export parity (`0.12.11`), `GET`/`HEAD /api/sports-edge/follow/summary` and Markdown brief exports (`/follow/export.md`, `/games/export.md`, `/scorecard.md`, `/ledger.md`), caller-override and control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), token/cookie scrubbing, `.skip-link` navigation, clickable Games and Following triage chips and Clear/`Escape` resets (`0.12.12`), plus 25-header caller-override refusal across export and quant routes, bounded SQL `LIMIT` caps across store/line-store/refresh, NBSP/ZWSP/BOM/NUL CSV neutralization + URL/token scrubbing, `GET`/`HEAD` `Content-Length` + `X-Export-Count` parity on scorecard/ledger/quant routes, `prefers-reduced-motion: reduce`, explicit `download` filenames on all 12 export links, and `#teamSearch` `Escape` reset (`0.12.13`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sports-edge/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/sports-edge/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/sports-edge.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sports-edge/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/sports-edge/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

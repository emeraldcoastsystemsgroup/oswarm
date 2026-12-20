# Fantasy Football

Manage the fantasy football team you actually have. It reads your own ESPN league with your own connection, scores ESPN's raw projections with your league's own scoring rules (ESPN publishes stats, not points, and this package holds no stat table), and sets the lineup with the best chance of beating the team you play this week - which starts the volatile player when you are an underdog and the steady one when you are favoured, always beside what the safest lineup would have won. It prices every roster move over the rest of the season: a waiver board with a bid and a drop on every row, trades both managers gain from, and a one-week streaming lane. A league typed in by hand works with no ESPN connection at all. Your team, your leagues and your ledger are yours alone: no other user, operator included, can see them. Every lineup is recorded before kickoff and graded against what was actually started. It advises; you act.

Package `fantasy-football`, version **0.4.5**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/fantasy-football/oshal-app.yaml).

## First workflow

1. Connect your own ESPN league and select your team.
2. Inspect projections under that league's scoring rules and review a lineup or roster recommendation against the source data.

Open **Fantasy Football** (`/api/fantasy-football/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `espn-fantasy` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/fantasy-football/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`, `fantasy-leagues`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `lm-api-reads.fantasy.espn.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/fantasy-football/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `ff_leagues`, `ff_projections`, `ff_player_weeks`, `ff_calls`, `ff_manual_leagues`, `ff_weeks`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.4.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.5.4`):** Pure-DOM Week by week status/outcome/search filter toolbar and caller-scoped native CSV/JSON attachment exports (`GET /api/fantasy-football/record/export.{csv,json}`) with formula neutralization (`0.5.1`), realised win rate vs claimed `P(win)` grading and calibration ledger (`0.5.0`), bye-week roster outlook summary with `HEAD` export parity and `.skip-link`/`Escape` accessibility (`0.5.2`), `GET`/`HEAD /api/fantasy-football/record/export.md` Markdown briefs, caller-override and control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), credential redaction and `#weekClearFilter` recovery (`0.5.3`), plus 19-header pre-read caller-override refusal in shared `requireSub`, explicit SQL `LIMIT` caps in `fantasy-store` and `fantasy-grading`, DEL/ZWNJ/ZWJ/NBSP/ZWSP/BOM/NUL CSV neutralization + URL/provider-key scrubbing, `GET`/`HEAD` `Content-Length` + `X-Export-Count` parity on `/record` and `/quant/*`, explicit `download` attributes, and toolbar-wide `Escape` reset (`0.5.4`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/fantasy-football/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/fantasy-football/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/fantasy-football.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/fantasy-football/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/fantasy-football/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

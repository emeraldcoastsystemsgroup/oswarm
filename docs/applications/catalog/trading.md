# Intelligent Trades

Your stock portfolio and trading desk. Connect your brokerage account (Charles Schwab) to see its positions, day change and how it performed over a week, a month or a year against the S&P 500; research stocks; and test strategies in a separate paper book, with a decision trail from signals to orders. Trading actions follow the connected account's supported controls. Cash equities. No crypto.

Package `intelligent-trades`, version **1.62.5**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/trading/oshal-app.yaml).

## First workflow

1. Connect a supported brokerage account and inspect positions and the displayed performance period.
2. Research a stock or run a paper strategy test; inspect the paper/live posture before any separately authorized order workflow.

Open **Intelligent Trades** (`/api/trading/`), **World Intelligence** (`/api/world/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [World Intelligence](world.md), [Futures Research](futures-research.md), [Print Ingest](print-ingest.md) |
| Optional connectors | `finnhub` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/trading/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `bound-workflow-results`, `futures-forward-receipts`, `futures-archive-import`, `world-data`, `rag`, `specialist-context`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `www.sec.gov`, `data.sec.gov`, `finnhub.io`, `mba.tuck.dartmouth.edu`, `home.treasury.gov`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 14 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/trading/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_trading_watchlist`, `trading_paper_config`, `trading_paper_account`, `trading_paper_positions`, `trading_paper_orders`, `trading_paper_decisions`, `trading_paper_ticks`, `trading_paper_equity_daily` (see migrations for the rest). It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.55.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned `38f5f025` snapshot (through `1.64.0`):** AI Quant Desk multi-horizon benchmark evaluation, multi-session 18-hour equities/futures awareness and strategy-of-strategies regime selector (`1.63.0`), read-only owner-scoped watchlist summary (`GET`/`HEAD /api/trading/watchlist/summary`), formula-safe RFC 4180 CSV and credential-free JSON watchlist exports, caller-override header refusals and pure-DOM watchlist filter chips (`1.63.1`), plain-word watchlist Markdown brief export (`/watchlist/export.md`), Clear/`Escape` reset, skip-link accessibility, bounded 500-row reads, pre-read caller-override refusal, RFC-9110 `405` (`Allow: GET, HEAD`), invisible-char formula neutralization, and token scrubbing (`1.63.2`), plus `ENABLE` and `FORCE ROW LEVEL SECURITY` across all legacy trading tables, `user_sub`-scoped signal and calibration column fixes, and the 25-table normalized `native: relational` `pkg_intelligent_trades` schema (`scope_key`-led portfolio, paper book, committee, prediction calibration, backtest and strategy tables with `pool.relational` adapter, leaving the live order-authority closure untouched, `1.64.0`). These releases are newer than the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/trading/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/trading/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/intelligent-trades.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/trading/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/trading/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

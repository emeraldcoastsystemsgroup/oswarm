# Kalshi Prediction Markets

Browse Kalshi's open event contracts with a verdict on every one, and ask the quant why a bet is bad or good. Every open market is weighed the same way — its calibrated true probability (from settled-market history) versus price plus fees — and the markets with an edge are ranked with Kelly-sized stakes and explicit risk flags. Portfolio view and order placement ride the per-user connector, confirm-gated and demo-exchange-first (KALSHI_LIVE_ENABLED gates live money; every order and refusal is audited).

Package `kalshi`, version **1.10.7**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/kalshi/oshal-app.yaml).

## First workflow

1. Browse an open event contract and inspect its probability, price and verdict.
2. Ask the quant to explain the evidence and calibration; a displayed verdict is not an executed order or a guarantee.

Open **Kalshi** (`/api/kalshi/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | `kalshi` |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/kalshi/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `jarvis-briefings`, `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `api.elections.kalshi.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 4 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/kalshi/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `kalshi_orders`, `kalshi_predictions`, `kalshi_forecast_log`, `kalshi_scan_snapshots`, `kalshi_scan_settings`, `kalshi_scan_alerts`, `kalshi_calibration_walks`, `kalshi_calibration_samples` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.9.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.11.0`):** Read-only category edge breakdown (`GET /markets/summary`), formula-neutralized native CSV and JSON attachment exports (`GET`/`HEAD /markets/export` and `GET`/`HEAD /alerts/export`), and Scan/Alerts breakdown and export controls with zero order-path or migration changes (`1.10.8`), `HEAD /markets/summary` parity, strict query allowlisting, caller-override header refusal, `private, no-store` + `X-Export-Count` schema-versioned JSON exports and pure-DOM category chips with `.skip-link`/`Escape` reset (`1.10.9`), explicit bounded SQL `LIMIT` caps, owner-scoped `GET`/`HEAD /alerts/summary`, plain-word Markdown brief exports (`GET`/`HEAD /markets/export.md` and `/alerts/export.md`), 19 caller-override header refusals, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization with PEM/token scrubbing and interactive Scan/Alerts triage chips (`1.10.10`), 30-header pre-read caller-override rejection (`0` SQL) across export, summary, `/approvals-queue`, and `/home-summary` with `HEAD` `Content-Length` parity and credential scrubbing (`1.10.11`), plus `ENABLE` and `FORCE ROW LEVEL SECURITY` across all legacy Kalshi tables, calibration walk/sample foreign-key and anti-duplication constraints, and the normalized `native: relational` `pkg_kalshi` schema (`scope_key`-led scan runs, markets, predictions, orders, alerts, calibration walks/samples/bins, and `pool.relational` adapter, `1.11.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/kalshi/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/kalshi/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/kalshi.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/kalshi/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/kalshi/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Finance

Your household money in one place. Bring in the statement files your bank lets you download (CSV, OFX or QFX), or link your banks and brokerages (via Plaid — Open Swarm never sees your bank password), to see balances, net worth, the bills coming due (found in your repeating payments or, when you turn it on, in your own Gmail, kept once you confirm them), every payment that repeats with what it costs a year (keep it, track it as a bill or mark it to cancel), spending by category and month against your own plan, and what you are saving for, with a plain-English brief; brokerage holdings count toward net worth as they stood at the last sync, and how investments performed over time is not tracked here. Finance pays no bill; nothing is traded or moved. No crypto.

Package `finance`, version **1.8.9**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance/oshal-app.yaml).

## First workflow

1. Import a small bank statement in CSV, OFX or QFX format, or connect an account through the supported bank-linking flow.
2. Inspect Accounts and Transactions, then review Spending or Bills against the source statement.

Open **Finance** (`/api/finance/app`), **Accounts** (`/api/finance/p/accounts`), **Transactions** (`/api/finance/p/transactions`), **Bills** (`/api/finance/p/bills`), **Recurring** (`/api/finance/p/recurring`), **Spending** (`/api/finance/p/spending`); see the manifest for all 13 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Intelligent Trades](trading.md), [World Intelligence](world.md), [Kalshi Prediction Markets](kalshi.md), [Daily Trade Recap](daily-trade-recap.md) |
| Optional connectors | `google` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `payments`, `app-dependencies`, `specialist-context`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `gmail.googleapis.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

**Newer server shipments queued for the next public catalog cut (through `1.10.0`):** Plaid link, Update Mode and reconciliation (`1.9.0`), integer-cents recurring cancel-savings summary (`GET /api/finance/recurring`) and formula-safe recurring CSV export (`GET /api/finance/recurring/export.csv`, `1.9.4`), read-only goals filtering and summary (single-currency-honest integer cents), scope-override 400 refusal, and native `GET`/`HEAD` formula-safe goals CSV and credential-free JSON exports (`1.9.5`), native `GET`/`HEAD` credential-free integer-cents Goals Markdown (`/api/finance/goals/export.md`) and Recurring summary/CSV/JSON (`/api/finance/recurring/summary`, `export.csv`, `export.json`) exports, summary chips, Clear/`Escape` filter resets, and keyboard skip-link navigation (`1.9.6`), 29 canonical caller-override header refusals across Goals, Recurring and `home-summary`, ASCII control-character query rejection, RFC-9110 `405` and `HEAD` exact `Content-Length` parity, native `GET`/`HEAD /api/finance/recurring/export.md` (`#frExportMd`), unicode CSV formula neutralization and broadened credential scrubbing, explicit SQL `LIMIT` caps, `prefers-reduced-motion`, explicit `download` attributes, and `Escape` reset on `#frKindFilter` and `#frStatusFilter` (`1.9.7`), plus `ENABLE` and `FORCE ROW LEVEL SECURITY` across all 23 legacy finance tables, tenant-guarded `ON CONFLICT` upserts, bill/goal/account cascade foreign keys, anti-duplication unique indexes, and the normalized `native: relational` `pkg_finance` schema and `pool.relational` adapter (`1.10.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares 7 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_finance_items`, `oshal_finance_data`, `oshal_finance_payments`, `oshal_finance_analysis`, `finance_books`, `finance_accounts`, `finance_transactions`, `finance_imports` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.6.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/finance.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/finance/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

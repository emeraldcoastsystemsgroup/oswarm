# Business Ledger

Double-entry books for your business. One book for the company with a separate ledger for each business line inside it, a ready chart of accounts, automatic entries for deposits, invoices, payments, payouts, refunds and materials, monthly closing, an integer-cents General Ledger account register with interactive drill-down, accountant CSV statement exports (`journal.csv`, `trial-balance.csv`, `pnl.csv`, `general-ledger.csv`), and trial balance, profit and loss, balance sheet, AR aging, sales-tax summary and earned-budget reports per business line or for the whole company. Posted entries are never edited or deleted; a correction is a reversing entry.

Package `business-ledger`, version **1.2.0**, suite `ai-finance`. Admitted to the public native catalog under Option B (queued for the next [public catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) snapshot cut; not yet present in the December 17 `38f5f025` snapshot).

## First workflow

1. Create a company book with its business lines and seeded chart of accounts (confirm-gated write).
2. Post a balanced manual entry or service event, inspect trial balance, P&L, balance sheet, General Ledger account register drill-down, AR aging or accountant CSV statement exports, and soft-lock or close a monthly period when reconciled.

Open **Business Ledger** (`/api/business-ledger/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this review |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

Check the package notes (`business-ledger/README.md`) once the next catalog snapshot publishes for feature-specific usage details.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

No model in the loop (T0): every feature of this application is deterministic code (`rating.features: []`).

Declared server capabilities: `application-authorization`, `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

Named roles (`business-ledger/authorization.yaml`): `administrator`, `bookkeeper`, `accountant-viewer`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `ledger` (own), binding HTTP routes across viewing, posting, period closing, and CSV statement exports (`ledger.export`). Inspect its permission and binding tables for the exact scope of a read, export, posting or period close.

Manifest scope: `person`. The package declares 2 migration files (`migrations/001-business-ledger.sql` and `migrations/002-business-ledger-immutability-and-rls.sql`, enforcing `BEFORE UPDATE` and `BEFORE DELETE` immutability triggers plus `ENABLE` and `FORCE ROW LEVEL SECURITY` on all 8 tables); review its manifest (`business-ledger/oshal-app.yaml`) and migration files for saved records. Declared SQL tables include `ledger_entities`, `ledger_business_lines`, `ledger_accounts`, `ledger_periods`, `ledger_period_audit`, `ledger_journal_entries`, `ledger_journal_lines`, `ledger_posting_rules`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, and destructive data removal are separate operations. Back up work that matters.

## Version and verification boundary

This package is **absent from the default installer catalog** and was admitted after the December 17 `38f5f025` snapshot cut. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination and [repositories and compatibility](../../releases-and-compatibility.md) for snapshot cutover status.

**Newer server shipments queued for the next public catalog cut (through `1.5.0`):** IRS Schedule C and quarterly tax set-aside reporting with confirm-gated reserve transfer staging and Balance Sheet / Schedule C CSV exports (`1.3.0`), IRS Form 1099-NEC subcontractor worksheets, `vendor_ref` line tagging and formula-safe 1099-NEC CSV exports (`1.4.0`), AR aging filter and summary controls (`bucket`, `q`, `min_balance_cents`), scope-override query rejection, and native `GET`/`HEAD` formula-safe `ar-aging.csv` and credential-free `ar-aging.json` exports bound under `ledger.export` (`1.4.1`), credential-free `GET`/`HEAD` `ar-aging.md` Markdown attachment exports, overdue summary chips, Clear/`Escape` filter reset, and keyboard skip-link navigation (`1.4.2`), 29 canonical caller-override header refusals across ledger routes and `home-summary`, ASCII control-character query rejection, RFC-9110 `405` and `HEAD` exact `Content-Length` parity, unicode CSV formula neutralization and broadened credential scrubbing, explicit SQL `LIMIT` caps in `lib/ledger-store.js`, `prefers-reduced-motion`, explicit `download` attributes, and `Escape` reset on `#ar-bucket` (`1.4.3`), plus entity/account/business-line/reversal foreign-key constraints, single-reversal partial unique index, account-code filter `JOIN` fix in `balances()`, and the normalized `native: relational` `pkg_business_ledger` schema decomposing posting-rule lines into typed child rows (`1.5.0`).

The package declares `business-ledger/tests/test-lab.yaml` and a pending audit record (`audits/business-ledger.json`). Test declarations describe scope rather than a passed run, and the public audit record must be read for its actual status once published; publication is not workflow certification.

[Public catalog repository](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) · [Application product guide](README.md) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Print Ingest

An inbound virtual printer for the swarm: a document printed to the Open Swarm virtual printer, or sent to its inbox, is filed into the swarm's knowledge, never printed on paper. Everything lands in one inbox with a recommended filing — a bot's corpus, the swarm's shared knowledge, or private to you — and nothing is written until you approve it. It cannot print to a home or office printer.

Package `print-ingest`, version **0.5.4**, suite `ai-knowledge`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/oshal-app.yaml).

## First workflow

1. Send a small test document to the virtual printer or its supported inbox.
2. Inspect its Print Inbox entry and proposed filing destination, then review and file it into the intended knowledge collection.

Open **Print Inbox** (`/api/print-ingest/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | `jarvis`, [Intelligent Trades](trading.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `rag`, `application-authorization`, `experience-roles`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/authorization.yaml): `reader`, `printer`, `publisher`, `administrator`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `app` (own), `intake` (own), `rag.private` (own), `rag.shared` (tenant), `rag.bot` (tenant). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `print_intake`, `print_intake_rule`. Declared knowledge collections: `print-drop-*`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.4.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.6.0`):** Owner-scoped Print Inbox summary (`GET`/`HEAD /api/print-ingest/documents/summary`), formula-safe RFC 4180 CSV filing audit export (`GET`/`HEAD /api/print-ingest/documents/export.csv`) and on-demand inbox search/source filter toolbar bound to existing `app.open` and `intake.read` permissions (`0.5.6`), plus `>= 44px` phone tab pills and title-edit control hardening (`0.5.5`); strict query allowlisting, `GET`/`HEAD /api/print-ingest/documents/export.json` credential-free schema export and pure-DOM source chips with `.skip-link`/`Escape` reset (`0.5.7`); 30-header pre-read caller-override refusals across export, intake and `home-summary` routes, PEM/credential redaction, Unicode formula neutralization, RFC-9110 `405`/`HEAD` parity, `LIMIT 1` approve lookup bounds and inline filtered-empty clear recovery (`0.5.8`); plus explicit literal `ENABLE` and `FORCE ROW LEVEL SECURITY` and natural unique indexes on `print_intake` and `print_intake_rule` alongside the 7-table `native: relational` `pkg_print_ingest` [relational PostgreSQL package store](../relational-package-store.md) schema and `pool.relational` adapter decomposing `native_rag_collections` mega-rows into normalized collection, document, and `<= 32 KiB` chunk rows (`0.6.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/print-ingest.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/print-ingest/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Ambient Recall

Ask what someone said across your own ambient transcripts, maintain your continuously learned personal profile (identity, address, contact details, preferences, and household facts), and build Eavesdrop Business Cards for people in your conversations — exact counts, verbatim quoted receipts with assistant-voice playback, open asks and commitments beside their source quotes, per-person consent controls, and weekly topic trends. Opt-in, owner-private, no audio stored.

Package `person-model`, version **1.2.8**, suite `ai-knowledge`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/person-model/oshal-app.yaml).

## First workflow

1. Inspect the ambient records your own account has admitted, or review your saved personal profile.
2. Ask a narrow recall question and verify its transcript source; inspect any proposed profile or business-card update before keeping it.

Open **Ambient Recall** (`/api/person-model/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/person-model/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.2.4** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.3.0`):** Business-card relationship and open-commitment filters plus owner-scoped privacy-redacted native CSV and JSON exports (`GET /api/person-model/profile-cards/export.csv` and `export.json`, `1.2.10`), and `>= 44px` phone touch targets on Recall controls (`1.2.9`), `GET`/`HEAD /profile-cards/summary` and `/profile-cards/export.md` Markdown brief export, `HEAD` export parity, leading-whitespace formula neutralization and pure-DOM summary chips with Arrow/`Escape` navigation (`1.2.11`), single-card Markdown brief exports, control-character query rejection, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and Clear/`Escape` reduced-motion accessibility (`1.2.12`), 36-header canonical pre-read caller-override refusal across export, app and UI routes with RFC-9110 `405`/`HEAD` parity (`1.2.13`), plus the 6-table `native: relational` `pkg_person_model` [relational PostgreSQL package store](../relational-package-store.md) schema (`fact_norm` and `name_norm` anti-duplication unique constraints) and primary-read/dual-write `pool.relational` adapter (`1.3.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/person-model/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/person-model/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/person-model.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/person-model/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/person-model/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

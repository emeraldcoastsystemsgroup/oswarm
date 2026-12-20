# Daily Trade Recap

Review saved trade-recap work and receive owner-qualified recorded-report updates in Jarvis. The existing approval-gated media workflow renders and emails the after-close recap; briefing collection reads its report journal and does not generate reports or trade.

Package `daily-trade-recap`, version **1.3.11**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/daily-trade-recap/oshal-app.yaml).

## First workflow

1. Open Recap Review and inspect a recorded report and its owned trade inputs.
2. Review the proposed render and email workflow before approval; inspect the resulting journal record and delivery result.

Open **Recap Review** (`/api/daily-trade-recap/review`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Vids Studio](vids.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/daily-trade-recap/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `jarvis-briefings`, `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.3.9** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned `38f5f025` snapshot (through `1.3.15`):** owner-scoped read-only recap journal summary (`GET`/`HEAD /api/daily-trade-recap/summary`), `HEAD` parity across `/history` and `/export.csv`, formula-safe RFC 4180 CSV plus credential-free JSON and Markdown brief exports (`/export.json`, `/export.md`), 403 caller-override header refusal, strict query allowlisting, and pure-DOM status chips with `.skip-link` and `Escape`/Clear search reset (`1.3.14`), plus 30-header pre-read `403` caller-override refusal across `/home-summary` and archive routes, credential/PEM scrubbing across all summary/history/export outputs, RFC-9110 `405` (`Allow: GET, HEAD`) parity, control-char search rejection, and `Escape`-to-clear + `aria-live="polite"` toolbar polish (`1.3.15`). These releases are newer than the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/daily-trade-recap/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/daily-trade-recap/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/daily-trade-recap.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/daily-trade-recap/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/daily-trade-recap/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

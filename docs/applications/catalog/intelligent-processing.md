# Intelligent Processing

A queue for self-monitoring alerts that need a root cause: file the alert as a ticket and it runs Intelligent Operations' RCA pipeline (investigate, review, revise), proposing a fix for an operator to run. On this installation no alert source opens these tickets and the platform's System Health and Pipeline Admin screens are not available, so tickets are filed by hand with the alert text.

Package `intelligent-processing`, version **1.1.2**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-processing/oshal-app.yaml).

## First workflow

1. Open the queue and inspect a self-monitoring alert's ticket and source evidence.
2. Inspect investigation/review results and any proposed fix; the installed RCA pipeline must report readiness and an operator separately decides whether to run the fix.

Open **Intelligent Processing** (`/apps/intelligent-processing/ui/index.html`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Intelligent Operations](intelligent-operations.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-processing/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.1.6`):** Read-only caller-scoped filtered queue summary (`GET`/`HEAD /api/intelligent-processing/queue/summary`), formula-safe RFC 4180 CSV and credential-free JSON native exports (`GET`/`HEAD /export.{csv,json}`) and DOM-only queue search/export toolbar (`1.1.4`), plus `>= 44px` phone touch targets (`1.1.3`); strict query pollution rejection (`400`), leading-whitespace/NUL/BOM CSV formula neutralization, `GET`/`HEAD /export.md` Markdown export, zero-`innerHTML` UI and `.skip-link`/`Escape`/Clear filters recovery (`1.1.5`); plus 30-header pre-read `403` caller-override refusals (zero ticket port reads), RFC-9110 `405` (`Allow: GET, HEAD`) and expanded credential scrubbing (`1.1.6`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-processing/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-processing/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/intelligent-processing.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

The presence of an RCA queue does not establish that the deployed investigation/review/fix pipeline is ready. Read its installed refusal or readiness result before relying on automation.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-processing/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-processing/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

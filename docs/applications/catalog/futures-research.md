# Futures Research

Walk-forward CME and Micro futures study reviews, proposal review queue, and forward-call grading with explicit adoption in Intelligent Trades and zero order execution.

Package `futures-research`, version **1.2.0**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/futures-research/oshal-app.yaml).

## First workflow

1. Open a walk-forward study and inspect its period, inputs and grading.
2. Review a proposal and forward calls; explicit adoption belongs in Intelligent Trades and this research surface executes no orders.

Open **Futures Research** (`/api/futures-research/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Intelligent Trades](trading.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/futures-research/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `bound-workflow-results`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.2.4`):** Interactive root, status and keyword filtering on `GET /overview`, formula-neutralized native CSV and JSON audit exports (`GET`/`HEAD /export`), interactive workspace filter toolbar (`1.2.1`), and dedicated concierge routing keywords (`1.2.0`), strict query allowlisting and caller-override header refusal on `/overview` and `/export`, `HEAD /overview` parity, `private, no-store` + `X-Export-Count` schema-versioned JSON export and pure-DOM summary chips with `.skip-link`/Arrow/`Escape` navigation (`1.2.2`), and credential-free Markdown queue brief exports (`GET`/`HEAD /export?format=md` and `/export.md`), bounded `?limit=` (`1..100`), 19 caller-override header refusals, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization, interactive status triage chips and reduced-motion accessibility (`1.2.3`), plus 30-header pre-read caller-override rejection (`0` ticket reads), credentialed-URL and vendor token scrubbing, and toolbar accessibility (`1.2.4`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/futures-research/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/futures-research/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/futures-research.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/futures-research/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/futures-research/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

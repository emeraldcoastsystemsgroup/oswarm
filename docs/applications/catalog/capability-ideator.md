# Capability Ideator

Discover sourced tools and integration opportunities for business processes, grounded in installed applications and explicit connection requirements.

Package `capability-ideator`, version **1.1.11**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideator/oshal-app.yaml).

## First workflow

1. Describe one business process with its inputs and desired output.
2. Review the proposed sourced tools, connection requirements and verification steps against the applications actually installed.

Open **Capability Ideator** (`/api/capability-ideator/review`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideator/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `operator`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.9** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.1.15`):** Operator and `@app-admin` owner-scoped read-only native `GET`/`HEAD /api/capability-ideator/review/export.csv` and `export.json` attachment exports with formula neutralization, DOM-only Recorded work status filtering, query-synced export links and Directory match counter (`1.1.13`), plus `>= 44px` phone touch targets across Brief inputs and controls (`1.1.12`); plus 12-header `403 caller_override_refused` guard, array/object query pollution rejection, leading-whitespace/NUL/BOM CSV formula neutralization, `GET`/`HEAD` Markdown report brief, `412px` overflow fix and clickable `>= 44px` status chips (`1.1.14`), plus 35-header pre-read caller-override refusal across `/home-summary` and review routes with `HEAD` `Content-Length` parity, control-char and bounded query rejection, and credential scrubbing (`1.1.15`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideator/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideator/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/capability-ideator.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideator/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideator/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Hello Open Swarm

The minimal working example — two route modules (one application route plus the /_smoke readiness route) and one ribbon tile. Copy it to start a new extension.

Package `hello-oshal`, version **1.2.9**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/hello-oshal/oshal-app.yaml).

Names in this guide follow current Open Swarm wording; package versions and contract links remain pinned to the snapshot above.

## First workflow

1. Open **Hello Open Swarm** and read its example page.
2. Request /api/hello-oshal/ping on your server and inspect the package identity; use this as the starting point for your own package.

Open **Hello Open Swarm** (`/api/hello-oshal/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/hello-oshal/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data. Declared knowledge collections: `hello-oshal-*`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.2.5** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.2.12`):** `Cache-Control: private, no-store`, `X-Content-Type-Options: nosniff`, `HEAD` support, read-only `GET`/`HEAD /status.json` with allowlisted `?download=1` attachment export, and full-page DOM-only diagnostics with `>= 44px` Recheck and Download controls (`1.2.10`), plus `GET`/`HEAD /api/hello-oshal/status.csv` and `/status.md` exports, caller-override and control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), formula-safe CSV and credential scrubbing, skip-link (`#skipHello`) and `prefers-reduced-motion` polish (`1.2.11`), plus full 36-header canonical caller-override refusal, ZWNJ/ZWJ formula leads, expanded Basic/AWS/SID/`hf_`/JWT credential scrubbing, and native export hardening (`1.2.12`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/hello-oshal/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/hello-oshal/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/hello-oshal.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/hello-oshal/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/hello-oshal/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

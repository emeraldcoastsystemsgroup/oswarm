# AI Bake-Off

Race one job across every AI lane you already have — each bot x harness x provider pairing — grade every output on the shared quality judge against your own rubric, and get one recommendation: the cheapest lane that still clears your quality bar, and what switching saves per month. Refuses to recommend anything it cannot honestly measure.

Package `bake-off`, version **1.1.10**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/bake-off/oshal-app.yaml).

## First workflow

1. Choose a small job, available AI lanes and a rubric that defines a useful output.
2. Run the comparison and inspect the individual outputs, quality grades and measured costs before adopting the recommendation.

Open **AI Bake-Off** (`/api/bake-off/`), **AI Bake-Off Review** (`/api/bake-off/review`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/bake-off/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `tool-registry`, `notifications`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 2 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/bake-off/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `bake_off_jobs`, `bake_off_runs`, `bake_off_results`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.9** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.1.13`):** Owner-scoped portfolio metrics summary (`GET /summary`), formula-neutralized native CSV and JSON attachment exports for benchmark jobs and per-job reports (`GET`/`HEAD /jobs/export` and `/jobs/:id/report/export`), and DOM-only job filter/summary and report export controls (`1.1.11`); 403 caller-override header refusal across all routes, strict query pollution rejection, whitespace/NUL/BOM CSV formula neutralization, `GET`/`HEAD` Markdown brief exports and clickable lane/verdict summary chips (`1.1.12`); plus 19-header pre-read refusal, control-char query rejection, RFC-9110 `405` (`Allow: GET, HEAD`) across read-only routes, `HEAD /jobs/:id/report` `Content-Length` + `X-Export-Count` parity, DEL/NBSP/ZWSP/BOM/NUL CSV neutralization + URL/key scrubbing, explicit SQL `LIMIT` caps, inline Clear/`Escape` controls, and review `.skip-link` + `prefers-reduced-motion` (`1.1.13`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/bake-off/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/bake-off/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/bake-off.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/bake-off/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/bake-off/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Venture Plan

Turn an idea into the venture document set a real decision needs — bill of materials, landed cost, channel margin, profit, cash and working capital, schedule, org, funding ask. Bots supply assumptions with a source, a band and a confidence; a deterministic engine does every calculation. Every number is either computed and traceable, or visibly a labelled guess you should go replace with a quote.

Package `venture-plan`, version **1.5.9**, suite `ai-finance`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/oshal-app.yaml).

## First workflow

1. Create an idea and inspect the assumptions, sources and base case proposed for it.
2. Review the bill of materials, cost, margin, cash and funding documents together; change an assumption and inspect the resulting document set.

Open **Venture Plan** (`/api/venture/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `deck-generation`, `notifications`, `app-dependencies`, `application-authorization`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/authorization.yaml): `member`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `venture` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 8 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `venture_ventures`, `venture_assumptions`, `venture_scenarios`, `venture_runs`, `venture_vendors`, `venture_bom_lines`, `venture_quotes`, `venture_schedule_tasks` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.5.4** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.6.3`):** Assumption Ledger search, confidence and domain triage filter bar, formula-safe direct assumption register CSV and JSON attachment exports (`GET /ventures/:id/assumptions/export.{csv,json}` bound to existing `venture.export`, `1.6.0`), stable Word download / digest handoff metadata (`1.5.8`), owner-scoped `GET`/`HEAD /ventures/:id/assumptions/summary` and `HEAD` export parity (`59/256` bindings), deterministic sorting, strict query allowlists, and `.skip-link`/`Escape` filter polish (`1.6.1`), owner-scoped assumption register Markdown brief exports (`GET`/`HEAD /ventures/:id/assumptions/export.md`, `61/256` bindings), RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization with credential redaction and `>= 44px` desktop/phone reduced-motion accessibility (`1.6.2`), plus 29 canonical (+ `x-run-as`, case-insensitive) pre-read caller-override header refusals across `home-summary` and register routes, `home-summary` `405`/`HEAD` parity and credential scrubbing, `X-Export-Count`, explicit SQL `LIMIT` bounds in `venture-store.ts`, and explicit `download` attributes on `#asmExportCsv`/`#asmExportJson`/`#asmExportMd` (`1.6.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/venture-plan.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/venture-plan/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

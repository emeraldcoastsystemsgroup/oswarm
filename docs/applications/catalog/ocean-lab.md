# Ocean Lab

Ambient-energy design lab — model a machine that moves on tidal and current flow or on the soil thermal gradient, size its rotor with real blade-element momentum theory, and export printable geometry. Three surfaces: a harvest siting console (energy budgets, seasonal gap analysis, storage sizing), a blade studio (NACA sections, panel-method polars, Cp sweeps, STL/OBJ/SCAD/DXF export), and the Explorer — the design study's 300 mm wave explorer as a saved vehicle whose sea-state table, year and stage recompute from its design vector, with its eleven parts as CAD Studio programs and a displacement budget that gates the stage. Every model runs in-process and deterministically; every site parameter is illustrative, not surveyed, and no hardware was built.

Package `ocean-lab`, version **1.3.8**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/ocean-lab/oshal-app.yaml).

## First workflow

1. Choose a tidal/current or thermal design and enter its site and machine parameters.
2. Inspect the modeled rotor or energy results and geometry in the lab, then review an exported printable model.

Open **Harvest Console** (`/api/ocean-lab/harvest-console`), **Blade Studio** (`/api/ocean-lab/blade-studio`), **Explorer** (`/api/ocean-lab/explorer`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [CAD Studio](cad-studio.md), [Embodied Swarm](embodied.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/ocean-lab/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/ocean-lab/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `ocean_lab_vehicle`, `ocean_lab_vehicle_limit`, `ocean_lab_vehicle_run`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.3.5** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned `38f5f025` snapshot (through `1.4.6`):** Harvest Console and Blade Studio BEMT CSV exports (`1.4.0`–`1.4.1`), seawater measured-mass displacement check (`1.4.2`), owner-scoped vehicle portfolio summary (`GET`/`HEAD /api/ocean-lab/vehicles/summary`) and formula-safe RFC 4180 CSV vehicle and displayable-run exports (`GET`/`HEAD /api/ocean-lab/vehicles/export.csv` and `/vehicles/:id/runs/export.csv`, `1.4.3`), strict query and caller-override header refusals, bearer/token scrubbing, clickable Explorer medium chips, skip-link navigation and owner-scoped structured JSON vehicle and displayable-run exports (`GET`/`HEAD /api/ocean-lab/vehicles/export.json` and `/vehicles/:id/runs/export.json`, `1.4.4`), and credential-free Markdown vehicle and run brief exports (`GET`/`HEAD /api/ocean-lab/vehicles/export.md` and `/vehicles/:id/runs/export.md`), 16 caller-override header refusals, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and Clear/`Escape` reduced-motion accessibility (`1.4.5`), plus bounded `listVehicles` (`1..500`) and SQL `LIMIT` caps on `listLimits` (`200`) and `listRuns` (`500`), 29-header pre-read caller-override refusal (`0` SQL), and PEM/token scrubbing (`1.4.6`). These releases are newer than the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/ocean-lab/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/ocean-lab/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/ocean-lab.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/ocean-lab/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/ocean-lab/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

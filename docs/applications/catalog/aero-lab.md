# Aero Lab

Persistent-flight design lab — shape a solar-endurance aircraft with real sliders (span, area, aspect ratio, battery, cells, buoyancy fraction, site, season), run it through the validated aerosim engine (wing polar, 24 h energy limit cycle, admissibility screen), read the verdict with real plots (SOC trace, polar, drag buildup, margins), and download the build package (STL / DXF / BOM). A design concierge turns plain language into a design vector; the deterministic engine is the only source of numbers.

Package `aero-lab`, version **1.4.8**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/aero-lab/oshal-app.yaml).

## First workflow

1. Set a site, season and aircraft dimensions in Aero Lab.
2. Run the endurance model, inspect the wing polar and daily energy balance, then compare a changed design with the first run.

Open **Aero Lab** (`/api/aero-lab/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/aero-lab/README.md) for feature-specific requirements.

The manifest declares **544–2176 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/aero-lab/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `aero_lab_vehicle`, `aero_lab_vehicle_evaluation`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.5** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.4.15`):** SHA-256 hashed export runs recorded as evaluation `N` (`POST /vehicles/:id/evaluations`, `1.4.10`), structured Floater printed CAD Studio and `BOM_v2.csv` bought parts model (`GET /vehicles/:id/parts` and `/:partId`, `1.4.11`), generated vehicle Markdown design document (`GET /vehicles/:id/design.md`) and per-part Open in CAD Studio handoff (`1.4.12`), real-chain preset certification (`POST /certify`) and physical build-evidence reconciliation gate (`1.4.13`), owner-scoped `GET`/`HEAD` vehicle portfolio and parts/BOM summaries and formula-safe CSV/JSON/Markdown exports (`/vehicles/{summary,export.csv,export.json,export.md}`, `/vehicles/:id/parts/{summary,export.csv,export.json,export.md}`), keyboard skip-link navigation, and pure-DOM parts triage chips, search, and Clear/`Escape` reset (`1.4.14`), plus 29 canonical pre-read caller-override header refusals across `home-summary` and vehicle/parts/design routes, RFC-9110 `405` and `HEAD` `Content-Length` + `X-Export-Count` parity, ASCII control-character query refusal, Unicode/BOM/NUL CSV formula neutralization, credential scrubbing, explicit SQL `LIMIT` caps, and `prefers-reduced-motion` accessibility (`1.4.15`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/aero-lab/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/aero-lab/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/aero-lab.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/aero-lab/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/aero-lab/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

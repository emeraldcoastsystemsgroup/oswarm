# CAD Studio

Build parametric CAD parts with selectable base and feature properties, native geometry rebuilds and STEP exports.

Package `cad-studio`, version **0.5.13**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cad-studio/oshal-app.yaml).

## First workflow

1. Create a parametric part and select its base or a feature.
2. Change a dimension, rebuild the native geometry and inspect the saved model and STEP export.

Open **CAD Studio** (`/api/cad-studio/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Scan to Print](scan-to-print.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cad-studio/README.md) for feature-specific requirements.

The manifest declares **800–3200 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cad-studio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `cad_model`, `cad_revision`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.5.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.5.26`):** Owner-scoped CAD model portfolio summary (`GET`/`HEAD /api/cad-studio/models/summary`), formula-safe RFC 4180 CSV model and feature exports (`GET`/`HEAD /api/cad-studio/models/export.csv` and `/models/:modelId/features/export.csv`) and DOM-only parts filter/export toolbar (`0.5.23`), CAD-10 candidate comparison, scan-reference deviation analysis, validated prismatic structural screening with SHA-256 evidence digest and confirm-gated revision release (`0.5.22`), strict query allowlists and `GET`/`HEAD` credential-free JSON/CSV export parity with deterministic sorting (`0.5.24`), owner-free Markdown brief exports (`GET`/`HEAD /api/cad-studio/models/export.md` and `/models/:modelId/export.md`) with caller-override and control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), credential redaction and Clear/`Escape` triage controls (`0.5.25`), plus 29 canonical caller-override header refusals pre-read across `home-summary` and CAD export routes, `home-summary` RFC-9110 `405` + `HEAD` parity + tile scrubbing, broadened PEM/Basic/Bearer/JWT/Slack/AWS/URL/vendor redaction, `X-Export-Count`, explicit SQL `LIMIT` caps in `model-store`, `.cs-skip-link:focus-visible`, and native `download` attributes on 3D/print links (`0.5.26`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cad-studio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/cad-studio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/cad-studio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cad-studio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cad-studio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

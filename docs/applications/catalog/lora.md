# LoRA Studio

Owned character identity and dataset captions with in-place editing, worker-confirmed synchronization and guarded training.

Package `lora`, version **1.10.14**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/oshal-app.yaml).

## First workflow

1. Create a character identity and review the images and captions in its dataset.
2. Confirm worker synchronization before requesting training; inspect the recorded training result.

Open **LoRA Studio** (`/api/lora/ui`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`, `authenticated-artifacts`, `application-authorization`, `signed-package-callbacks`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/authorization.yaml): `viewer`, `trainer`, `source-editor`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `lora` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

The package declares 12 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_lora_characters`, `oshal_lora_models`, `oshal_lora_scores`, `oshal_lora_cell_images`, `oshal_lora_dataset_images`, `oshal_lora_dataset_staging`, `oshal_lora_callback_grants`, `oshal_lora_callback_nonces` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.10.4** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.10.20`):** owner-scoped model version summary (`GET`/`HEAD /api/lora/models/summary`), formula-safe RFC 4180 CSV export (`GET`/`HEAD /api/lora/models/export.csv`) and Step 3 version filter toolbar (`1.10.17`), redacted structured JSON export (`GET`/`HEAD /api/lora/models/export.json`) with clickable Step 3 status summary chips (`1.10.18`), credential-free Markdown model report export (`GET`/`HEAD /api/lora/models/export.md`) with RFC-9110 `405` (`Allow: GET, HEAD`) and `Clear`/`Escape` triage controls (`1.10.19`), plus 29 canonical caller-override header refusals pre-read across `home-summary` and model exports, RFC-9110 `405` + `HEAD` parity on `home-summary`, explicit SQL `LIMIT 200`/`1`/`500` bounds across owner read queries, NBSP/ZWSP/BOM/NUL CSV formula neutralization, PEM/Basic/Slack/AWS/JWT scrubbing, `X-Export-Count`, native `download` attributes, `.skip-link:focus-visible`, `prefers-reduced-motion`, and Clear focus return (`1.10.20`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/lora.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/lora/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

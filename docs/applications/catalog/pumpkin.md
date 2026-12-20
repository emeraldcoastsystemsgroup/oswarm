# Pumpkin

Animated talking jack-o'-lantern Halloween prop - project a glowing procedural pumpkin face into an inflatable, with a lip-syncing mouth. The public browser demo has locally interactive control, projector, voice, saved looks, and same-device remote tabs without server writes or AI spend; signed-in mode adds owner-scoped cross-device pairing and autonomous pumpkin-bot replies.

Package `pumpkin`, version **1.4.5**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pumpkin/oshal-app.yaml).

## First workflow

1. Open the local interactive pumpkin demo and choose a saved look.
2. Try the local voice or projector controls and inspect the visible face and mouth response before configuring external equipment.

Open **Pumpkin** (`/api/pumpkin/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pumpkin/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pumpkin/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `pumpkin_presets`, `pumpkin_settings`, `pumpkin_responses`, `is`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.4.10`):** Owner-scoped saved-lines summary (`GET`/`HEAD /api/pumpkin/responses/summary`), formula-safe RFC 4180 CSV export (`GET`/`HEAD /api/pumpkin/responses/export.csv`) and Saved lines filter and export toolbar (`1.4.7`), plus `>= 44px` phone touch targets on review controls (`1.4.6`), `HEAD` summary/export parity with `Content-Length`, credential-free JSON saved-lines export, deterministic sorting, strict query allowlists and `.skip-link`/`Escape` accessibility (`1.4.8`), and credential-free saved-lines Markdown brief exports (`GET`/`HEAD /api/pumpkin/responses/export.md`), 15 caller-override header refusals, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and full-toolbar `Escape` reduced-motion accessibility (`1.4.9`), plus `MAX_CUSTOM_PRESETS` (`200`) SQL cap, full 35-header caller-override refusal across export, `/home-summary`, and review routes, RFC-9110 `405`/`HEAD` parity, and credential scrubbing (`1.4.10`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pumpkin/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/pumpkin/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/pumpkin.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pumpkin/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/pumpkin/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Animatronics

The motion layer for a Halloween prop or any servo animatronic. Describe the rig — servos with calibration and software limits, grouped into an eye gimbal, eyelids, a neck, a jaw or an arm — build a pose library (LOOK_LEFT, BLINK, JAW_OPEN) and timed scenarios, and the server compiles them to a 50 Hz frame stream, rehearses them on rate-limited servos with a supply budget, and streams the exact controller lines from the page over Web Serial to an ESP32 or Arduino driving a PCA9685. Look-at splits a bearing between eyes and neck. Arm with a confirm, e-stop always. The director in the chat rail edits and rehearses the same libraries; it cannot arm or play.

Package `animatronics`, version **0.2.9**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/animatronics/oshal-app.yaml).

## First workflow

1. Describe the rig's servos, calibration and software limits.
2. Create and preview a pose sequence within those limits before separately enabling physical hardware.

Open **Animatronics** (`/api/animatronics/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Embodied Swarm](embodied.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/animatronics/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/animatronics/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `animatronic_rig`, `animatronic_run`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.2.6** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.2.22`):** Owner-scoped workshop summary (`GET /summary`), formula-safe RFC 4180 CSV and credential-free JSON native attachment exports (`GET`/`HEAD /rigs/export` and `/rigs/:rigId/runs/export`) and pure-DOM rig filter/export controls (`0.2.19`), shared `servos-catalog` data export for Circuit Lab (`0.2.18`), `HEAD` summary/export parity with `Content-Length`, deterministic rig/run sorting, strict query allowlists, and `.skip-link`/`Escape` accessibility (`0.2.20`), credential-free Markdown brief exports (`GET`/`HEAD /rigs/export.md` and `/rigs/:rigId/runs/export.md`), RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and reduced-motion/Clear filter accessibility (`0.2.21`), plus 35 canonical pre-read caller-override header refusals across exports and `/home-summary`, explicit SQL `LIMIT 200` on `listRigs`, `/home-summary` `405`/`HEAD` parity, extended credential redaction and CSV control-char stripping, `>= 44x44px` filter/export controls, and toolbar-wide `Escape` filter reset (`0.2.22`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/animatronics/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/animatronics/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/animatronics.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/animatronics/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/animatronics/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Camera Ops

Remote camera control — connect to a GoPro (and other Wi-Fi/USB cameras) and drive it: start/stop recording, take photos, switch modes, change settings, and run a low-latency preview. A control concierge turns natural language into one validated command; a human confirms anything destructive. Sim engine built in, real GoPro (Open GoPro HTTP) at the camera node. Does not read SmartThings devices, smart-home cameras, or refrigerator/appliance interior cameras (Smart Home handles those).

Package `camera`, version **1.2.10**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/camera/oshal-app.yaml).

## First workflow

1. Connect a supported camera and inspect its preview and current mode.
2. Choose a supported capture or setting change and verify the camera's response and resulting media.

Open **Camera Ops** (`/api/camera/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/camera/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.2.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.3.3`):** remote Captures filter and export toolbar, operator Command history viewer, and read-only native CSV/JSON attachment exports (`/audit`, `/audit/export.csv`, `/captures/export.csv`, `/captures/export.json`, `1.3.0`), operator fleet health summary (`GET /fleet/summary`), structured audit JSON attachment export (`GET`/`HEAD /audit/export.json`), Fleet Health summary strip, and command history search filter (`1.3.1`), plus native credential-free Markdown exports (`GET`/`HEAD /captures/export.md`, `/audit/export.md`, `/fleet/summary/export.md`), leading-whitespace/NUL CSV formula neutralization, caller-override header rejection, RFC-9110 `405` (`Allow: GET, HEAD`) parity, interactive kind/outcome filter chips, Clear/`Escape` filter resets, and keyboard skip-link navigation (`1.3.2`), plus 30-header pre-read caller-override guards across base/export routes and `/home-summary`, credential/PEM scrubbing across exports/audit/home-summary, RFC-9110 `405` and `GET`/`HEAD` parity on base routes, control-char filter rejection, and `aria-live="polite"` + filtered-empty `Clear filters` focus recovery (`1.3.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/camera/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/camera/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/camera.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/camera/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/camera/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

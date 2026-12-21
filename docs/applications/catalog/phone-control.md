# Phone & Device Control

Unified live-image console for computers (pointer in touch or mouse mode, keyboard, special keys, monitors, file transfer, clipboard, lock on end), RDP host setup with a port check, Android phones and Fire TV / Android TV over Wi-Fi, and iPhone AirPlay screen mirroring (UxPlay) with calibrated Bluetooth pointer & keyboard (`OSHAL-KB`), dedicated Phone/TV and Connection Concierge, screenshots, session recordings, quality presets, chat and whiteboard overlays. On a saved Android or Fire TV it plays a show or film by its name in Prime Video, resuming where the person left off, opens a title's link in its streaming app, and says what the TV is playing. It also says which streaming apps a saved Android or Fire TV has, among Netflix, Prime Video, Disney+, Max, Hulu, YouTube and the Open Swarm TV app, and keeps them in the person's device inventory.

Package `phone-control`, version **1.20.6**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/oshal-app.yaml).

## First workflow

1. Select the intended connected computer, Android phone or TV and inspect its live image and connection state.
2. Use a supported control, then verify its visible effect and end the session with the intended lock setting.

Open **Phone & Device Control** (`/api/phone-control/ui`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/README.md) for feature-specific requirements.

The manifest declares **48–192 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `storage`, `app-dependencies`, `test-catalog`, `application-authorization`, `experience-roles`, `intent.run`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/authorization.yaml): `viewer`, `reader`, `operator`, `editor`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `execution` (own), `configuration` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 2 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `phone_control_blobs`, `phone_control_devices`, `phone_control_revisions`, `phone_control_frames`, `phone_control_commands`, `phone_control_audit_log`. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.15.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.22.0`):** Your devices connection and control status filter plus read-only owner-scoped native CSV and JSON attachment exports (`devices.{csv,json}` and `history.{csv,json}`, bound to existing `execution.view` and `execution.read` permissions, `1.21.0`), single-orb Device/Connection Concierge host coordination (`1.20.7`), owner-scoped `GET`/`HEAD /exports/summary` and `HEAD` export parity with live `#deviceSummaryChips` (`1.21.1`), credential-free `GET`/`HEAD /api/phone-control/exports/{devices,history}.md` Markdown briefs, duplicate/control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), keyboard `.skip-link` and unified Clear filter controls (`1.21.2`), 29 canonical caller-override header refusals across `/exports/*` and `home-summary`, `home-summary` RFC-9110 `405` + `HEAD` parity + last-action scrubbing, unicode CSV formula neutralization and broadened credential scrubbing, explicit SQL `LIMIT` caps in `lib/db.js`, and explicit `download` attributes on all six export links (`1.21.3`), plus the 10-table `native: relational` `pkg_phone_control` [relational PostgreSQL package store](../relational-package-store.md) metadata schema and dual-write `pool.relational` adapter projecting saved phones/TVs, discovered TV apps, computer reports, history, session preferences, chat, normalized whiteboard stroke points, and capture/transfer metadata while keeping binary screenshots, recordings, and file transfers on disk (`1.22.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/phone-control.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/phone-control/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Drone Ops

Drone fleet automation control — arm, take off, fly waypoint missions, and coordinate multi-drone fleet plans inside a hard geofence with deterministic separation checks. A flight-planning concierge drafts single or fleet missions from natural language; a human approves every flight. Sim engine built in, MAVLink (ArduPilot/PX4) at the drone node.

Package `drone`, version **1.4.4**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone/oshal-app.yaml).

## First workflow

1. Open the fleet console and inspect telemetry and the configured geofence.
2. Review a draft mission and its deterministic separation checks in simulation before considering a separately authorized device command.

Open **Drone Ops** (`/api/drone/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`, `location`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.4.10`):** Owner-scoped saved mission analytics (`GET`/`HEAD /api/drone/missions/summary`), formula-neutralized RFC 4180 CSV export (`GET`/`HEAD /api/drone/missions/export.csv`) and on-demand Plan rail Missions filter/export toolbar (`1.4.7`), corridor and formation mission draft handoffs with Drone Relay (`1.4.6`), `>= 44px` phone touch-target hardening (`1.4.5`), strict query allowlisting and credential-free JSON mission export (`1.4.8`), plus credential-free `GET`/`HEAD /api/drone/missions/export.md` Markdown briefs, caller-override and control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), token scrubbing and query-synced Plan rail Markdown export and no-match Clear recovery (`1.4.9`), plus full 42-header caller-override refusal across exports and `/home-summary`, `MAX_EXPORT_MISSIONS = 200` cap, ZWNJ/ZWJ formula leads, PEM/credential scrubbing, `realpathSync` UI containment, and `>= 44x44px` toolbar controls with `Escape` reset (`1.4.10`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/drone.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

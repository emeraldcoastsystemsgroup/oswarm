# Drone Relay

Design a chain of mini drones that relays commands and telemetry drone to drone so one can work beyond the base link: size the hop from a link budget on ESP-NOW, Wi-Fi Direct, Wi-Fi mesh, BLE, LoRa or Wi-Fi HaLow, place the relay slots and spares, fail a relay in a simulated scenario and read how long the tip was out of reach and when the chain closed the gap and was restored — with the on-board and controller rules a companion firmware carries, and the signed, source-routed envelope shown hop by hop. Relays hover or perch, and a relay that never flew — a ground node on a short mast — holds an inner slot for days at no cost to the fleet; an out-of-band control channel (which, when it reaches, tells the far segment where to meet instead of leaving it to walk in blind) and a courier for bulk data are sized beside the chain, and every run states the buffer an outage costs. A chain may branch into a tree with a tip on each branch, or tile a survey area as a lattice the tip sweeps, and a saved formation drafts as a Drone Ops fleet mission that Drone Ops re-validates and a human approves there. A designer concierge sizes and explains through the same tools. Simulated; nothing here flies.

Package `drone-relay`, version **0.5.3**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone-relay/oshal-app.yaml).

## First workflow

1. Choose a radio technology and enter a link budget and proposed relay positions.
2. Inspect the calculated hops and telemetry path in the design model; a feasible model alone does not authorize a flight.

Open **Drone Relay** (`/api/drone-relay/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone-relay/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone-relay/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `drone_relay_plan`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.5.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned `38f5f025` snapshot (through `0.5.13`):** `LinkTransport`, CRC-8 ESP-NOW serial adapter and bench-probe vs link-budget diagnostics (`0.5.9`), owner-scoped saved relay-plan summary (`GET /plans/summary`), topology/feasibility/search filtering, formula-safe RFC 4180 CSV and owner-free JSON exports (`GET`/`HEAD /plans/export.{csv,json}`) and DOM-only sidebar filter/export controls (`0.5.10`), strict query and caller-override header refusals, credential redaction, clickable feasibility chips, skip-link navigation and owner-scoped Fleet Readiness Markdown brief export (`GET`/`HEAD /plans/export.md`, `0.5.11`), and single-plan Markdown brief exports, 16 caller-override header refusals, control-character query rejection, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and Clear/`Escape` reduced-motion accessibility (`0.5.12`), plus explicit SQL `LIMIT 500` in `plan-store`, 29-header pre-read caller-override refusal (`0` SQL), PEM/Basic/JWT/token redaction, and `home-summary` hardening (`0.5.13`). These releases are newer than the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone-relay/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone-relay/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/drone-relay.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone-relay/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/drone-relay/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

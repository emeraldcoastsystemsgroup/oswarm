# Smart Home

Control your smart home by chat. Connect a hub at /utilities (SmartThings or Google Nest); the home-bot reads your real devices + scenes via your connector token, inspects SmartThings appliances and Samsung Family Hub refrigerators (interior camera ViewInside / samsungce.viewInside snapshots, cooler/freezer temperatures, door sensors and live component capabilities), keeps the meals you plan and the items you say you bought beside the refrigerator's weekly check (what is inside the refrigerator is not read yet; your grocery list is kept by Shopping, not here), keeps a persistent Smart Home Operations Guide & Runbook, and turns "turn off the living room lights" into the right commands. Destructive actions (locks, garage, thermostat) are confirmed first. It also gives the weather forecast for any US city, address or ZIP code from the National Weather Service (weather.gov): today, tonight and the coming days. It finds the TVs and streaming sticks on your home network through your own computer (Samsung, Roku, Android, Google and Fire TV) and presses their buttons: wake, turn off, volume, mute, arrows, OK, Home, Back, and opening Open Swarm on the TV. On a Roku or a Samsung TV it also opens an application, lists the applications and says which one is in front (on a Roku a title too, by the application's own id for it). It cannot see a Roku's or a Samsung TV's screen: no screenshot and no on-screen text.

Package `home`, version **1.9.5**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/home/oshal-app.yaml).

## First workflow

1. Connect a supported home hub in Connections and read its actual device list.
2. Inspect a device or scene before requesting a supported change, then verify the device's returned state.

Open **Smart Home** (`/api/home/ui`), **Automations** (`/api/home/ui?view=automations`), **Drone Ops** (`/api/drone/app`), **Sat Ops** (`/api/sat/app`), **Pumpkin** (`/api/pumpkin/app`), **Spaces** (`/api/spaces/app`); see the manifest for all 8 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Drone Ops](drone.md), [Sat Ops](sat-ops.md), [Pumpkin](pumpkin.md), [Spaces](spaces.md), [Camera Ops](camera.md), [Phone & Device Control](phone-control.md), [Shopping](purchasing.md) |
| Optional connectors | `smartthings`, `google-home` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/home/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `nominatim.openstreetmap.org`, `api.weather.gov`, `api.smartthings.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.8.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.10.0`):** interactive category and room filters in the Smart Home overview plus read-only per-person inventory CSV (`GET /export/inventory.csv`) and credential-free diagnostics JSON (`GET /export/diagnostics.json`, `1.9.7`); per-person inventory summary (`GET /export/summary`), native Operations Guide Markdown attachment export (`GET`/`HEAD /export/runbook.md`), and per-person note removal (`1.9.8`); native `GET`/`HEAD` per-person Markdown inventory brief export (`/export/inventory.md`), pure-DOM overview and runbook triage with Clear/`Escape` resets and skip-link navigation, 15-header caller-override refusal, RFC 9110 `405` export method enforcement (`1.9.9`); 18-header canonical caller-override refusal across `/export/*`, `/home-summary`, and `DELETE /operations-guide/:id`, bounded collection caps (`500` inventory / `200` scenes & entries), NBSP/ZWSP/BOM/NUL CSV safety, provider-key/URL/password scrubbing, `X-Export-Count`, `prefers-reduced-motion`, and `Escape` resets on room/category controls (`1.9.10`); plus the 13-table `native: relational` `pkg_home` [relational PostgreSQL package store](../relational-package-store.md) schema and `pool.relational` adapter for operations-guide entries and weekly refrigerator meal/purchase records while excluding connector secrets and binary camera snapshots (`1.10.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/home). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/home) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/home.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/home/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/home/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

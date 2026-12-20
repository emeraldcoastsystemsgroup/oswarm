# Life

One desk for everything lifestyle: movies & TV, music, food delivery, rides, shopping, travel, payments, and the weekly AI Bake-Off — each already its own app, gathered here so you don't have to hunt the full catalog for them.

Package `life`, version **1.0.3**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/life/oshal-app.yaml).

## First workflow

1. Open Life and choose the relevant movie, music, shopping, food, ride or travel destination.
2. Complete the workflow in that member application and inspect its own connection and purchase handoff.

Open **Movies & TV** (`/api/movies/app`), **Music** (`/api/spotify/app`), **Order Food** (`/api/eats/app`), **Get a Ride** (`/api/rides/app`), **Shopping** (`/api/purchasing/chat`), **Travel** (`/api/travel/app`); see the manifest for all 8 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Movies & TV](movies.md), [Spotify](spotify.md), [Eats](eats.md), [Get a Ride](rides.md), [Shopping](purchasing.md), [Travel](travel.md), [Payments](payments.md), [AI Bake-Off](bake-off.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/life/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. This collection delegates work and records to its member applications; removing the collection does not by itself establish removal of member data. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.0.2** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.1.3`):** a read-only Life Desk Overview launcher surface (`/api/life/desk`, tab `life-desk`) gathering all 8 Life applications with category/readiness filtering and native CSV directory export (`1.1.0`), plus read-only readiness summary (`GET /api/life/desk/summary`), allowlisted JSON directory export (`GET /api/life/desk/directory.json`), keyboard skip-to-content link, and clickable pure-DOM readiness summary filters (`1.1.1`); plus `GET`/`HEAD /api/life/desk/directory.md` Markdown brief export, `HEAD` parity across `/apps`, `/summary` and `/directory.{csv,json,md}` with `X-Export-Count`/`Content-Length`, caller-override refusals and clickable readiness chips (`1.1.2`), plus full 36-header caller-override refusal across desk and `/home-summary`, RFC-9110 `405` (`Allow: GET, HEAD`) and `HEAD` `Content-Length` parity, and credential scrubbing (`1.1.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/life/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/life/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/life.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/life/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/life/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

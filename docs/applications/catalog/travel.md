# Travel

AI travel concierge (ADR-059) — search flights through Duffel, see an honest price read from the swarm's shared price history, watch routes for a fare drop, and book via a deep-link handoff. Hotels and cars are deep-link handoffs (Google Flights, Booking.com, Kayak). Other swarm bots can ask it to plan a trip or check a fare on a traveller's behalf.

Package `travel`, version **1.3.9**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/travel/oshal-app.yaml).

## First workflow

1. Search a specific flight route and dates and inspect the returned fare source.
2. Save a fare watch or follow the booking handoff; complete any booking with the named provider.

Open **Travel** (`/api/travel/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | `duffel` |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/travel/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `api.duffel.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

**Newer server shipments queued for the next public catalog cut (through `1.3.15`):** owner-scoped fare-watch budget summary (`GET /api/travel/watches/summary`), formula-safe CSV (`GET /api/travel/watches/export.csv`) and RFC 5545 `.ics` calendar export (`1.3.11`), owner-scoped recent trip search history summary and CSV export (`1.3.12`), strict unknown-query and caller-override header rejection, bearer/Duffel/booking-token scrubbing, native `GET`/`HEAD` JSON and Markdown fare-watch brief exports (`/api/travel/watches/export.json`, `/api/travel/watches/export.md`), clickable trip-type chips, and keyboard `.skip-link`/`:focus-visible` (`1.3.13`), plus native `GET`/`HEAD` recent trip search JSON and Markdown brief exports (`/api/travel/searches/export.json`, `/api/travel/searches/export.md`), clickable recent-search trip-type chips with Clear/`Escape` resets, and RFC 9110 `405` export ordering ahead of `DELETE /watches/:id` (`1.3.14`), plus 29 canonical caller-override header refusals pre-read across `home-summary`, `travel-export`, and `travel-routes`, RFC-9110 `405` + `HEAD` parity on `home-summary`, explicit SQL `LIMIT` bounds (`1`/`200`/`500`), NBSP/ZWSP/BOM/NUL CSV formula safety, PEM/Basic/Slack/AWS/vendor/JWT scrubbing across CSV/ICS/JSON/Markdown exports, `X-Export-Count`, and `prefers-reduced-motion` (`1.3.15`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/travel/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `travel_observations`, `travel_profile`, `travel_searches`, `travel_watches`, `travel_conversations`, `travel_messages`, `travel_feedback`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.3.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/travel/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/travel/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/travel.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/travel/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/travel/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Eats

AI food-delivery concierge: the real restaurants near your delivery address from Google Places, your tastes and allergies remembered, and a one-tap hand-off into Uber Eats at your address with the restaurant you chose. Other swarm bots can ask it to find food.

Package `eats`, version **1.5.10**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/eats/oshal-app.yaml).

## First workflow

1. Set your delivery address and inspect the nearby restaurants.
2. Choose a restaurant and review the handoff into Uber Eats; finish the order in that service.

Open **Order Food** (`/api/eats/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/eats/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `places.googleapis.com`, `maps.googleapis.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

**Newer server shipments queued for the next public catalog cut (through `1.5.15`):** owner-scoped hand-off history filtering, repeat-spot analytics (`GET /api/eats/orders/summary`) and formula-safe CSV/JSON exports (`1.5.11`–`1.5.12`); owner-scoped Markdown dining hand-off brief export (`GET`/`HEAD /api/eats/orders/export.md`), clickable time-window chips (`#handoffWindowChips`), and keyboard `.skip-link` (`1.5.13`); owner-scoped remembered-notes and dining-preferences summary plus formula-safe CSV/JSON/Markdown brief exports (`GET`/`HEAD /api/eats/notes/{summary,export.csv,export.json,export.md}`), clickable top-spot chips (`#handoffSpotChips`), Clear/`Escape` triage resets, and pure-DOM Settings remembered-notes triage (`#rememberedTools`) (`1.5.14`); plus 26 canonical caller-override header refusals pre-read across orders/notes/history/profile/home-summary, `LIMIT 1` profile read, RFC 9110 `405` + `HEAD` parity on `/home-summary`, `X-Export-Count`, NUL/NBSP/ZWSP/BOM CSV formula neutralization, PEM/Basic/Slack/vendor/JWT credential scrubbing, strict digits-only `days` and control-char query key rejection, `download` attributes, `prefers-reduced-motion`, `.skip-link:focus-visible`, and Clear focus return (`1.5.15`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares 2 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/eats/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `eats_profile`, `eats_carts`, `eats_cart_items`, `eats_orders`, `eats_conversations`, `eats_messages`, `eats_feedback`, `eats_place_lookups` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.5.5** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/eats/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/eats/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/eats.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/eats/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/eats/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

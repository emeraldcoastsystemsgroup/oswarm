# Shopping

Keeps your grocery and shopping list and makes the grocery order from it. Add items by name ("add eggs, bread and bananas to my grocery list"), see what is on the list, tick items off, and say "order the groceries": the order is made from every item still to buy, each with its place at Walmart, where you add it to your Walmart cart and pay there. Nothing is bought or charged here. It also keeps your household's shopping notes and monthly budget, and where the installation runs Walmart's catalog it searches products, compares prices, finds deals and remembers the products you usually buy.

Package `purchasing`, version **1.5.3**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/purchasing/oshal-app.yaml).

## First workflow

1. Add several named items to your shopping list and inspect the saved list.
2. Tick off an item or request a grocery order, reviewing the proposed order and destination before proceeding.

Open **List** (`/api/purchasing/dashboard?view=lists`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | `walmart` |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/purchasing/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

**Newer server shipments queued for the next public catalog cut (through `1.6.6`):** price watches (`1.6.0`), List search/status filtering, integer-cent monthly budget vs. tracked handoffs (`GET /api/purchasing/budget`) and formula-safe List/Handoffs CSV exports (`1.6.3`), caller-scoped price-watch summary (`GET`/`HEAD /api/purchasing/price-watches/summary`) and native `GET`/`HEAD` price-watch CSV/JSON and full snapshot JSON exports with collapsible **Price watches** UI (`1.6.4`), credential-free `GET`/`HEAD /api/purchasing/export/brief.md` and `/price-watches/export.md` Markdown briefs, RFC-9110 `405` (`Allow: GET, HEAD`), keyword-synced List CSV/Markdown exports, keyboard `.skip-link` and Clear/`Escape` filter reset (`1.6.5`), plus NBSP/ZWSP/BOM CSV formula neutralization, expanded credential/user-subject scrubbing, explicit `download` attributes, full-toolbar `Escape` reset, and `prefers-reduced-motion` + `:focus-visible` rules (`1.6.6`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/purchasing/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `shop_tenants`, `shop_lists`, `shop_list_items`, `shop_preferences`, `shop_purchase_history`, `shop_feedback`, `shop_conversations`, `shop_messages` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.8** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/purchasing/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/purchasing/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/purchasing.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/purchasing/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/purchasing/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

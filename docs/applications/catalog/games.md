# Games

A focused cockpit toolbar with direct launchers for the AI Dungeon Master and Game Show.

Package `games`, version **1.1.3**, suite `ai-creative`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/games/oshal-app.yaml).

## First workflow

1. Open Games and choose D&D or Game Show.
2. Start the game in its owning application; saved sessions and multiplayer rules belong to that game.

Open **D&D** (`/api/dnd/table`), **Game Show** (`/api/game-show/stage`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Dungeon Master](dnd.md), [Game Show](game-show.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/games/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. This collection delegates work and records to its member applications; removing the collection does not by itself establish removal of member data. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.1** of this package. Its version matches this page, but matching version strings alone are not an acceptance result. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.1.7`):** Static Games Hub launcher surface (`games/ui/index.html`) set as the default view with mode filters, search, direct TV and Phone Clicker launch links, and on-demand installed-game status checks (`1.1.4`), live Games Hub summary chips, allowlisted URL filter deep-links (`?category=&q=`), Clear filters, Copy catalog JSON, formula-safe CSV/JSON catalog builders and Arrow/`Escape` keyboard navigation (`1.1.5`), plus strict hub query validation, keyboard skip-link (`#gamesHubMain`), `prefers-reduced-motion`, Copy brief MD with collapsible live Markdown catalog brief preview and credential scrubbing (`1.1.6`), plus NBSP/ZWSP/BOM/NUL CSV safety, URL/password/provider-key scrubbing, `MAX_CATALOG_GAMES` (`64`) cap, 18 canonical override-header helpers, pure-DOM **Copy catalog CSV**, and category chip `Escape` reset (`1.1.7`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

No Test Lab catalog is declared in this snapshot. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/games.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/games/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/games/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

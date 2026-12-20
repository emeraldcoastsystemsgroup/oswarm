# World Intelligence

Shared world intelligence — multi-source news feeds classified into a bias-aware sentiment graph read through Open Swarm's own observed outlet ratings (each source's lean and reliability against the other sources, with the counts and dates behind it), entity co-mention graph, and historical series. Ask the analyst "what's the press saying about X" and get a structured, bias-contextualized read, not a misleading average.

Package `world`, version **1.4.11**, suite `ai-knowledge`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/world/oshal-app.yaml).

## First workflow

1. Open World Intelligence and inspect a current event's source coverage.
2. Compare source lean, reliability and linked reports before using the graph's summary in a decision.

Open **World Intelligence** (`/api/world/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/world/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`, `world-data`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.4.8** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.5.3`):** By source keyword search and observed-rating status filter with native CSV/JSON sentiment exports (`1.5.0`), Entity graph co-mention search and type filter with native CSV/JSON neighbor exports (`1.5.1`), tracked subjects catalog summary and CSV/JSON exports (`GET`/`HEAD /api/world/entities/summary`, `/entities/export.csv`, `/entities/export.json`), keyboard `.skip-link`, and pure-DOM subject rail export controls (`1.5.2`), plus read-only Markdown brief exports (`GET`/`HEAD /api/world/sentiment/export.md`, `/neighbors/export.md`, `/entities/export.md`) with `X-Export-Count`, 24 canonical caller-override header refusals, bounded `limit`/`depth`/`days` collection caps, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM CSV formula neutralization and credential scrubbing, synced Markdown export links, pure-DOM `Escape`/Clear filter reset, `>= 44x44` desktop and phone controls, and `prefers-reduced-motion` styles (`1.5.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/world/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/world/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/world.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/world/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/world/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

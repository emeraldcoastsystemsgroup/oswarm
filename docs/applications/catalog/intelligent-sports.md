# Intelligent Sports

One front door for sport. Intelligent Sports is a group with no work of its own: one toolbar that opens its two member applications' screens. Fantasy Football manages your own fantasy football team, and Sports Edge follows a team's next game with an odds maker that is graded on closing-line value before it may stake anything. Each does its own work and keeps its own data.

Package `intelligent-sports`, version **1.0.5**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-sports/oshal-app.yaml).

## First workflow

1. Open Intelligent Sports and choose Fantasy Football or Sports Edge.
2. Inspect the team or matchup in its owning application, with its own source connection and rules.

This package opens member applications through its declared toolbar. It does not supply another copy of their editors.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Fantasy Football](fantasy-football.md), [Sports Edge](sports-edge.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `espn-fantasy` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-sports/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. This collection delegates work and records to its member applications; removing the collection does not by itself establish removal of member data. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.0.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.0.8`):** Registers standalone offline ADR-141 toolbar contract checks (`toolbar-contract`) and desktop/phone Chromium ribbon and grant-boundary E2E (`sports-ribbon-browser`) in `tests/test-lab.yaml` (`1.0.6`); hardened ADR-141 zero-code disk invariant, member `authorization.yaml` `<= 256` cap and zero-collision guards, active member checks and accessible Chromium ribbon verification (`1.0.7`); plus member compiled-route and `package-smoke` presence, forced-RLS migration parity, zero group `authorization`/`personas` directories and expanded Test Lab contract guards (`1.0.8`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

No Test Lab catalog is declared in this snapshot. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/intelligent-sports.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-sports/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-sports/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

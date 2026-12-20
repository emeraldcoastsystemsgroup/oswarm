# Home Workspace

One home ribbon for Smart Home, Switchboard, Social, Intelligent Career, Storage and Video Studio. Each destination remains owned by its member app.

Package `workspace`, version **1.0.2**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/workspace/oshal-app.yaml).

## First workflow

1. Open Home Workspace and choose one of its admitted application destinations.
2. Resume the work in that member's screen; it keeps its own data and role checks.

This package opens member applications through its declared toolbar. It does not supply another copy of their editors.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Smart Home](home.md), [Social](social.md), [Intelligent Career](career-hunter.md), [Storage](storage.md), [Switchboard](switchboard.md), [Video Studio](video.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `smartthings`, `google-home`, `linkedin`, `twitter`, `meta-business`, `facebook`, `google`, `anthropic`, `firecrawl`, `twilio`, `dropbox`, `github`, `google-drive`, `outlook`, `slack` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/workspace/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. This collection delegates work and records to its member applications; removing the collection does not by itself establish removal of member data. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.0.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.0.4`):** adds Switchboard Calendar to the My Day toolbar group and the Career stories readiness step to Setup, with standalone toolbar contract and Chromium ribbon tests registered in Test Lab; plus read-only workspace readiness summary/export parity, strict caller-override header refusal, pure-DOM filter chips and `.skip-link`/`Escape` keyboard accessibility (`1.0.4`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

No Test Lab catalog is declared in this snapshot. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/workspace.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/workspace/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/workspace/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

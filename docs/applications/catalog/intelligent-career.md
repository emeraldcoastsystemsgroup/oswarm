# Intelligent Career

One front door for your job search: the board, search, resume and strengthen tools and your profile picture, with account setup inside Career Settings and optional Social workspace access when your role allows it.

Package `intelligent-career`, version **1.1.15**, suite `ai-knowledge`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-career/oshal-app.yaml).

## First workflow

1. Open Intelligent Career and complete account setup in Career Settings.
2. Move between search, your board, resume and profile picture; the owning applications retain their records and approvals.

This package opens member applications through its declared toolbar. It does not supply another copy of their editors.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Intelligent Career](career-hunter.md), [Portrait Studio](portrait-studio.md), [Social](social.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `anthropic`, `firecrawl`, `google`, `twilio`, `microsoft`, `linkedin`, `twitter`, `meta-business`, `facebook` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-career/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. This collection delegates work and records to its member applications; removing the collection does not by itself establish removal of member data. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.13** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.1.18`):** Borrows Career's Interviews surface in the Job Search toolbar band and declares the package Test Lab catalog (`tests/test-lab.yaml`, bringing the store to `95/95` Test Lab parity, `1.1.16`), alongside Career's Goals tile (`1.1.15`); hardened ADR-141 zero-code disk invariant, member `authorization.yaml` `<= 256` cap and zero-collision guards, same-origin surface probes and accessible Chromium ribbon/setup/grant verification (`1.1.17`); plus member compiled-route and `package-smoke` presence, forced-RLS migration parity, zero group `authorization`/`personas` directories and expanded Test Lab contract guards (`1.1.18`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

No Test Lab catalog is declared in this snapshot. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/intelligent-career.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-career/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-career/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

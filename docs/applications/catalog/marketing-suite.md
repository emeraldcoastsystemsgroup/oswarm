# Marketing

One front door for taking a product to market. Marketing is a group with no work of its own: one toolbar that opens its member applications' screens, and a setup page that shows what is armed and what still needs you. Each member does its own work: Marketing Engine the campaign board with its consent gates and weekly scorecard, Switchboard the compose desk and scheduled calendar, Social your social presence and the signals you follow, and Brand Graphics, AI Office and Video Studio the graphics, decks and clips a launch needs.

Package `marketing-suite`, version **1.1.5**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-suite/oshal-app.yaml).

## First workflow

1. Open Marketing and read the setup page's armed and missing requirements.
2. Choose the campaign or content screen and perform the work in its owning member application.

This package opens member applications through its declared toolbar. It does not supply another copy of their editors.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Marketing Engine](marketing-engine.md), [Switchboard](switchboard.md), [Social](social.md), [Brand Graphics](brand-graphics.md), [AI Office](presentations.md), [Video Studio](video.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `linkedin`, `mastodon`, `bluesky`, `resend`, `google`, `google-search-console`, `posthog`, `twitter`, `meta-business`, `outlook`, `twilio`, `facebook`, `slack`, `dropbox`, `github`, `google-drive`, `microsoft` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-suite/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. This collection delegates work and records to its member applications; removing the collection does not by itself establish removal of member data. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.1.8`):** Declares explicit `ribbon.defaultView` (`marketing-engine`), resolves standalone toolchain checks in toolbar contract tests and registers `toolbar-contract` plus desktop/phone Chromium ribbon E2E in Test Lab (`1.1.6`); hardened ADR-141 zero-code disk check, member `authorization.yaml` `<= 256` cap and collision guards, active/same-origin URL safety and `1440x900`/`412x915` accessibility checks (`1.1.7`); plus expanded ADR-141 member Test Lab, owner-scoped `home-summary`, forced-RLS and README parity checks alongside Express-backed Chromium browser hardening (`1.1.8`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

No Test Lab catalog is declared in this snapshot. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/marketing-suite.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-suite/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-suite/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Identity Hub

Every account you've connected, in one place — click to jump straight into Gmail, LinkedIn, your smart-home app, and more, reconnect a login that's expired, or connect a new one. Plus an optional access review that flags what needs attention. Open Swarm never shows or hands back a password — this launches accounts you've already authorized.

Package `identity`, version **1.2.10**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/identity/oshal-app.yaml).

## First workflow

1. Open Identity Hub and inspect your connected accounts.
2. Reconnect an expired account or follow its destination link; review an optional access finding before changing a connection.

Open **Identity Hub** (`/api/identity/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/identity/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`, `jarvis-briefings`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.2.7** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.2.16`):** Your accounts search and status filter toolbar plus privacy-first metadata-only redacted connection inventory CSV and JSON exports (`GET /api/identity/inventory/export.csv` and `export.json`, `1.2.13`), `[hidden]` cascade hardening (`1.2.12`), `GET`/`HEAD /inventory/summary` and `HEAD /inventory/export.{csv,json}` parity and pure-DOM status chips with `.skip-link`/`Escape` reset (`1.2.14`), redacted Markdown connection inventory brief exports (`GET`/`HEAD /inventory/export.md`), control-character query rejection, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and reduced-motion/Clear filter accessibility (`1.2.15`), plus explicit SQL `LIMIT 500` cap on `expiringConnectionRows`, 32 canonical caller-override header refusals across `/inventory/*`, `/summary`, `/advice`, and `/briefings/collect` with `HEAD` `Content-Length` parity and RFC-9110 `405` guards, ZWNJ/ZWJ formula and provider-key scrubbing, and explicit `download` attributes with `>= 44x44px` controls and global `:focus-visible` outlines (`1.2.16`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/identity/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/identity/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/identity.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/identity/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/identity/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

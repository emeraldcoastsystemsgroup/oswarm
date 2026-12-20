# Bot Forge

Describe a task you want automated and the Forge interviews you (the task, its input, what it produces, how you know it worked, the trigger, what it may change and what it must not keep), then drafts a single-purpose application and lets you Inject it live into your personal scope after reviewing a clear Permission Preview — with zero git commit or manual App Loader step required.

Package `codex-packer`, version **1.3.2**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/codex-packer/oshal-app.yaml).

## First workflow

1. Describe a task to Bot Forge and answer its questions about inputs, output, trigger and allowed changes.
2. Review the drafted single-purpose application's permissions and retention before installing it through the normal application workflow.

Open **Bot Forge** (`/api/codex-packer/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/codex-packer/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.3.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.3.5`):** Pure-DOM workspace hardening (zero `innerHTML`, zero client blob URLs), filterable Starter Blueprints with 1-click Load into editor, Your Authored Bots search and `Live`/`Draft` status filter, and OIDC-authenticated native `GET`/`HEAD /api/codex-packer/blueprints/summary`, `export.csv` and `export.json` attachment exports with formula neutralization (`1.3.3`); plus 7-header caller-override refusals, array-query rejection, token scrubbing, `GET`/`HEAD /blueprints/export.md` Markdown brief export, `#skipForge` skip-link and clickable `#blueprint-approval-chips` (`1.3.4`), plus full 35-header pre-read caller-override refusal across all routes, RFC-9110 `405` (`Allow: GET, HEAD`) and `HEAD` `Content-Length` parity, and credential/PEM scrubbing (`1.3.5`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/codex-packer/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/codex-packer/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/codex-packer.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/codex-packer/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/codex-packer/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

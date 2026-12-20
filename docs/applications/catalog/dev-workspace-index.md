# Developer Workspace Index

Build a bounded, dev-console-only index of the local Open Swarm documentation and ask Jarvis for cited developer references.

Package `dev-workspace-index`, version **0.2.7**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dev-workspace-index/oshal-app.yaml).

## First workflow

1. As an admitted developer, build the bounded documentation index in the developer console.
2. Ask for a developer reference and open the returned citation to verify the answer.

Open **Developer Workspace** (`/api/dev-workspace-index/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dev-workspace-index/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `rag`, `app-dependencies`, `test-catalog`, `package-tools`, `application-authorization`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dev-workspace-index/authorization.yaml): `developer`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `workspace` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `operator`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data. Declared knowledge collections: `dev-workspace-*`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.2.5** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.2.11`):** Operator dev-mode gated `GET /documents` catalog filter and formula-neutralized native CSV and JSON attachment exports (`GET`/`HEAD /export`, bound under existing `workspace.read`) with source filter and export toolbar (`0.2.9`), `>= 44px` phone touch targets across all index controls (`0.2.8`), strict query allowlisting, token/secret scrubbing, `GET`/`HEAD /summary`, Markdown brief export (`GET`/`HEAD /export?format=md`) and clickable filter chips (`0.2.10`), plus 29 canonical caller-override header refusals, ASCII control-character query rejection, unicode CSV formula neutralization, broadened PEM/Basic/Bearer/JWT/Slack/AWS/URL credential scrubbing, `X-Export-Count`, RFC-9110 `405` on read-only routes, `prefers-reduced-motion` and `#clearFilter`/`Escape` reset (`0.2.11`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dev-workspace-index/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/dev-workspace-index/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/dev-workspace-index.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dev-workspace-index/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/dev-workspace-index/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

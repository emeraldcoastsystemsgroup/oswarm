# Capability Ideation

Describe a business process as a ticket and Capability Ideator proposes up to three tools or integrations for it, each with the inputs, steps, what it needs to verify and how to measure it. Opens Capability Ideator's review screen, where recorded work continues in Presentations or Venture Plan.

Package `capability-ideation`, version **1.0.2**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideation/oshal-app.yaml).

## First workflow

1. Create a process ticket with a concrete input and desired outcome.
2. Open Capability Ideator's review and inspect each proposal's prerequisites, verification plan and measurement.

Open **Capability Ideation** (`/apps/capability-ideation/ui/index.html`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Capability Ideator](capability-ideator.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideation/README.md) for feature-specific requirements.

The manifest declares **32–64 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.0.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.0.5`):** Owner-scoped read-only `GET /api/capability-ideation/summary` and native `GET`/`HEAD /runs/export.csv` and `export.json` attachment routes with formula neutralization, DOM-only Recorded work status/keyword filtering, query-synced native export links and Directory match counter (`1.0.3`), plus standalone brief preservation into Cockpit (`1.0.2`); plus 12-header `403 caller_override_refused` guard, array/object query pollution rejection, leading-whitespace/NUL/BOM CSV formula neutralization, `HEAD /summary` + `GET`/`HEAD /runs/export.md` Markdown brief and clickable `>= 44px` status chips (`1.0.4`), plus 35-header pre-read caller-override refusal with `HEAD` `Content-Length` parity, control-char and bounded limit (`1..50`) query rejection, credential scrubbing, and toolbar accessibility (`1.0.5`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideation/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideation/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/capability-ideation.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideation/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/capability-ideation/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

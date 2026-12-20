# Design Studio

The design-to-build process as one application, for anything. A product is a brief plus a chain of phases (brief, design, mechanical, electrical, sensors, controller, simulate, fabricate, build), each bound to the engine that produces its artifact (CAD Studio, Circuit Lab, embodied's plant and gate, the print service) or marked reasoned when no engine here solves it. Every phase is a poster whose stage is read from the engine when the page opens and never stored, with one button; a phase closes on a measured verdict recorded with the engine's evidence line and the artifact revision. The design partner on the right rail works through the chain with you. The spider is the first product; a lifting machine is the first whose plant is generated from its own design.

Package `design-studio`, version **0.4.17**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/design-studio/oshal-app.yaml).

## First workflow

1. Create a product brief and inspect its design-to-build phase chain.
2. Choose a phase, inspect its owning engine and inputs, and review the produced artifact before advancing.

Open **Design Studio** (`/api/design-studio/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [CAD Studio](cad-studio.md), [Circuit Lab](circuit-lab.md), [Embodied Swarm](embodied.md), [Scan to Print](scan-to-print.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/design-studio/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/design-studio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `design_project`, `design_binding`, `design_closure`, `design_mechanism`, `design_order`. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.4.10** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `0.4.25`):** CAD mass-budget closure verification and non-admin Engineer role readiness (`0.4.14`–`0.4.18`), caller-scoped project progress summary (`GET`/`HEAD /api/design-studio/projects-summary`), formula-safe RFC 4180 CSV and credential-free JSON exports (`/api/design-studio/projects-export?format=csv|json`), and a pure-DOM Products filter/summary/export toolbar (`0.4.24`), plus credential-free Markdown product summary export (`GET`/`HEAD /api/design-studio/projects-export?format=md`), bounded SQL `LIMIT` caps (`MAX_LIST_PROJECTS = 500`, `MAX_LIST_CLOSURES = 5000`), 15 canonical caller-override header refusals (`400`, pre-read), guarded RFC 9110 `405`, explicit `Content-Length` & `HEAD` parity, NUL/NBSP/ZWSP/BOM CSV formula neutralization, and token/user-subject scrubbing (`0.4.25`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/design-studio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/design-studio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/design-studio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/design-studio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/design-studio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

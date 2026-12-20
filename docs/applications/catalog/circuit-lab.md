# Circuit Lab

A local circuit and mechanism lab the swarm can drive. Place batteries, resistors, LEDs, capacitors, switches, transistors, op-amps, relays, regulators, a 555, a sequenced pin, an H-bridge, signal sources, an Arduino Uno running your sketch, DC motors, hobby servos, steppers with a step/dir driver, gears, loads, torsion springs, belted pulleys and a crank-slider on a schematic, wire them, and a real SPICE solver (ngspice, in the package's engine container) runs the transient: waveforms, per-part readings, warnings, and gears that turn on the canvas at their solved speed. Ask the concierge for a change in plain words and it edits the same circuit through the package's tools, so the person, the bot and any MCP client iterate on one design.

Package `circuit-lab`, version **0.9.9**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/circuit-lab/oshal-app.yaml).

## First workflow

1. Place a small circuit's components and wire their connections in the lab.
2. Run the model and inspect the measured circuit response before changing a component value or exporting the design.

Open **Circuit Lab** (`/api/circuit-lab/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Animatronics](animatronics.md), [CAD Studio](cad-studio.md), [Embodied Swarm](embodied.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/circuit-lab/README.md) for feature-specific requirements.

The manifest declares **288–1152 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 2 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/circuit-lab/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `circuit_design`, `circuit_run`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.9.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.9.17`):** Owner-scoped circuit design portfolio summary (`GET`/`HEAD /api/circuit-lab/designs/summary`), formula-safe RFC 4180 CSV design and parts exports (`GET`/`HEAD /api/circuit-lab/designs/export.csv` and `/designs/:designId/parts/export.csv`) and DOM-only design filter/export toolbar (`0.9.14`), shared `bought-parts-catalog` hardware data export (`0.9.13`), `HEAD` summary/export parity, credential-free JSON design/parts exports, keyboard `.skip-link`/`Escape` filter polish and standalone toolchain portability (`0.9.15`), credential-free Markdown design/active-circuit brief exports (`GET`/`HEAD /api/circuit-lab/designs/export.md` and `/designs/:designId/export.md`), explicit `LIMIT 500` SQL bounds, RFC 9110 `405` (`Allow: GET, HEAD`), NUL/NBSP/ZWSP/BOM formula neutralization and reduced-motion accessibility (`0.9.16`), plus 29 canonical (+ `x-act-as`) pre-read caller-override header refusals across `home-summary` and design export routes, `home-summary` `405`/`HEAD` parity and credential scrubbing, explicit SQL `LIMIT 1` bounds on `getDesign`/`getRun`, and toolbar-wide `Escape` filter reset (`0.9.17`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/circuit-lab/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/circuit-lab/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/circuit-lab.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/circuit-lab/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/circuit-lab/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

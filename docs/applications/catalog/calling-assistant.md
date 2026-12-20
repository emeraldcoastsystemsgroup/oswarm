# Calling Assistant

Configurable phone tasks with a reusable tool, operator bot, workflow, audio tests and call reports.

Package `calling-assistant`, version **0.1.16**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/oshal-app.yaml).

## First workflow

1. Create a small phone task with its intended recipient and outcome.
2. Review the call setup and connection before starting; inspect the resulting call report.

Open **Calling** (`/api/calling-assistant/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `twilio` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `voice`, `application-authorization`, `package-tools`, `signed-package-callbacks`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/authorization.yaml): `caller`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `calling` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `calling_settings`, `calling_runs`, `calling_turns`, `calling_events`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.1.14** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `0.1.20`):** read-only owner-scoped Call reports summary (`GET /api/calling-assistant/reports/summary`) and formula-safe CSV export (`GET /api/calling-assistant/reports/export.csv`) with toolbar (`0.1.17`), owner-scoped `GET`/`HEAD /api/calling-assistant/reports/export.json` with clickable status chips (`0.1.18`), native Markdown report export (`GET`/`HEAD /api/calling-assistant/reports/export.md`), RFC-9110 `405` (`Allow: GET, HEAD`), duplicate-query rejection and `Clear`/`Escape` triage controls (`0.1.19`), plus 19 canonical caller-override header refusals pre-auth/pre-read, control-character and overlength (`>120`) query rejection, unicode CSV formula neutralization and expanded credential scrubbing across summary/CSV/JSON/Markdown, explicit SQL `LIMIT` caps (`oshal_connections` `100`, `calling_turns` `200`), global `nosniff`, explicit `download` attributes, full-toolbar `Escape` reset, and `prefers-reduced-motion` (`0.1.20`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/calling-assistant.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calling-assistant/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

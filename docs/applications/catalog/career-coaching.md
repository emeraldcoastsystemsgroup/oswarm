# Career Coaching

Share a summary of your job search with your career coach for a few days, and stop sharing whenever you like. Your coach sees counts by stage and, if you choose, your applications and next steps; never your résumé, documents, mail or saved searches. Coaches see what their clients shared with them.

Package `career-coaching`, version **0.1.3**, suite `ai-knowledge`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/oshal-app.yaml).

## First workflow

1. Open Share with a coach and choose which job-search summary to share and for how long.
2. Check the shared view, then stop sharing and verify the coach's access closes.

Open **Share with a coach** (`/api/career-coaching/?view=share`), **Shared with me** (`/api/career-coaching/?view=coach`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Intelligent Career](career-hunter.md) |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `app-dependencies`, `test-catalog`, `application-authorization`, `experience-roles`, `person-status.read`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/authorization.yaml): `seeker`, `coach`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `coaching-share` (own), `coaching-card` (own), `coaching-summary` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `cc_people`, `cc_coach_codes`, `cc_previews`, `cc_links`, `cc_snapshots`, `cc_link_drops`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

This package is **absent from the default installer catalog**. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.2.2`):** Interactive coach client search/stage triage and seeker share-status filtering plus strictly read-only native `GET`/`HEAD` RFC 4180 CSV attachment exports (`shared-with-me/export.csv` bound to `coaching.summary.read` and `shares/export.csv` bound to `coaching.share.read`, with zero client blob URLs and zero SQL migration changes, `0.2.0`); read-only `GET`/`HEAD` `/shares/{summary,export.json,export.md}` and `/shared-with-me/{summary,export.json,export.md}` (`summary-v1` projected, fail-closed `503` when `person.status` is unavailable) and clickable stage/state chips with `.cc-skip-link`/`Escape` reset (`0.2.1`); plus 35 canonical caller-override header refusals, fail-closed ASCII control-character query rejection, Unicode/BOM CSV formula neutralization, credential scrubbing, RFC-9110 `405` (`Allow: GET, HEAD`), explicit `cc_links` SQL `LIMIT` caps, `#cc-main` focus target, `prefers-reduced-motion`, and toolbar-wide `Escape` filter reset (`0.2.2`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/career-coaching.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-coaching/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

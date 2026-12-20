# Calendar Preparation

Add, change and cancel meetings on your Google Calendar or in this app once you approve each one, single or repeating; see your upcoming Google Calendar events live, prepare reviewed gift, meal, travel and meeting plans, and receive an opt-in cited brief before a meeting.

Package `calendar`, version **1.5.1**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calendar/oshal-app.yaml).

## First workflow

1. Open Calendar and inspect upcoming events and their Google or Open Swarm source labels.
2. Draft a small event or meeting change, approve its exact card and inspect the resulting event in its owning calendar.

Open **Calendar** (`/api/calendar/review`), **Meeting briefs** (`/api/calendar/review?view=briefs`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `google-calendar` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calendar/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `google-calendar`, `jarvis-briefings`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `www.googleapis.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `person`. The package declares 7 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calendar/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `calendar_preparation_snapshots`, `calendar_meeting_briefs`, `calendar_own_events`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.2.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.7.3`):** RFC 5545 iCalendar month export (`GET /api/calendar/events/export.ics`), formula-safe CSV agenda export, conflict detection and deterministic free/busy open-slot finder (`1.7.0`), owner-scoped schedule summary (`GET /api/calendar/events/summary`), credential-free `GET`/`HEAD` JSON and Markdown agenda exports, and `HEAD` + `Cache-Control: private, no-store` + exact `Content-Length` parity across all exports (`1.7.1`), plus leading-whitespace/NUL CSV formula neutralization, caller-override header and duplicate-query rejection (`400`), RFC-9110 `405` (`Allow: GET, HEAD`) parity, interactive source filter chips, Clear/`Escape` filter resets in Month summary & export, and keyboard skip-link navigation (`1.7.2`), plus 29 canonical caller-override header refusals pre-read across `home-summary` and `own-events`, RFC-9110 `405` + `HEAD` parity on `home-summary`, SQL `LIMIT 1` on `calendar_preparation_snapshots`, NBSP/ZWSP/BOM/NUL CSV formula neutralization, PEM/Basic/Bearer/Slack/AWS/vendor/JWT scrubbing across summary/CSV/JSON/Markdown exports, `X-Export-Count`, native `download` attributes, Clear focus return, and `prefers-reduced-motion` (`1.7.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calendar/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/calendar/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/calendar.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calendar/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/calendar/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

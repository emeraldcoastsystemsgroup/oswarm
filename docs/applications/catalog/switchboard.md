# Switchboard

Every line, one board. Switchboard pulls your mail, DMs, texts, calls, and social mentions into a single prioritized stream — the Today board — so you triage your whole day in one place instead of app-hopping. The Streams desk manages your outbound posts CMS-style: drafts move through review, approval, scheduling, and publish with per-channel variants and revision history. Reads run on your own connector tokens; ranking and drafting run on the communications bot with cost captured per user. Nothing is sent or posted without your say-so.

Package `switchboard`, version **0.7.6**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/switchboard/oshal-app.yaml).

## First workflow

1. Connect an intended communication source and open Today.
2. Open a prioritized item in Inbox or Threads, review a reply in Compose and inspect its result before moving on.

Open **Today** (`/api/switchboard/today`), **Inbox** (`/api/switchboard/inbox`), **Threads** (`/api/switchboard/inbox?group=person`), **Calendar** (`/api/switchboard/calendar`), **Compose** (`/api/switchboard/compose`), **Stage** (`/api/switchboard/compose`); see the manifest for all 9 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Intelligent Communication](email-summarizer.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Feeds](feeds.md) |
| Optional connectors | `google`, `outlook`, `twilio`, `linkedin`, `twitter`, `meta-business`, `facebook`, `slack` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/switchboard/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `media-generation`, `memory`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `gmail.googleapis.com`, `www.googleapis.com`, `graph.microsoft.com`, `slack.com`, `api.twitter.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 3 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/switchboard/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_switchboard_reply_outbox`, `oshal_switchboard_stream_posts`, `oshal_switchboard_stream_variants`, `oshal_switchboard_stream_revisions`, `plus`, `oshal_switchboard_scheduled_posts`, `oshal_switchboard_workspaces`, `oshal_switchboard_workspace_accounts`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.7.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `0.7.13`):** Owner-scoped Streams pipeline summary (`GET /streams/summary`), formula-safe RFC 4180 CSV and credential-free JSON native attachment exports (`GET`/`HEAD /streams/posts/export`) and filter-synced Export CSV/JSON controls (`0.7.10`), X short MP4 video upload, LinkedIn digitalmedia asset upload and `artifacts.accepts` media intake in Compose (`0.7.9`), strict query allowlisting and `HEAD /streams/summary` parity (`0.7.11`), credential-free `GET`/`HEAD /api/switchboard/streams/posts/export.md` Markdown briefs, caller-override and bounded `limit` (`1..500`)/control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), token scrubbing and `#emptyClearFilters` recovery (`0.7.12`), plus 29 canonical caller-override header refusals pre-read across `home-summary` and Streams export routes, `home-summary` RFC-9110 `405` + `HEAD` parity, broadened PEM/Basic/Bearer/JWT/AWS/Slack/URL/vendor scrubbing across exports and `502` responses, explicit SQL `LIMIT` caps on owner-scoped Streams queries, and Today `:focus-visible` + full `prefers-reduced-motion: reduce` (`0.7.13`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/switchboard/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/switchboard/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/switchboard.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/switchboard/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/switchboard/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

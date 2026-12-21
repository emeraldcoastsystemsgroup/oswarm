# Intelligent Communication

Your inbox, calendar, social channels and day in one surface. Reads the signed-in user's own connected Gmail + Google Calendar or Outlook / Microsoft 365 mail + calendar, builds a prioritized "My Day" digest, drafts replies with the communications bot, and publishes to the person's own X, LinkedIn, Facebook Page, Slack and Mastodon accounts from a Buffer-style desk: write once, customize per channel, add to the queue, schedule or post now, answer Slack and X mentions in place, and announce a live stream on every channel. Sending mail is a single explicit-confirm gated action; every social publish goes out on the person's own connection through the kernel. The bot does the reasoning on its own harness/model with cost captured per user.

Package `email-summarizer`, version **1.8.6**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/email-summarizer/oshal-app.yaml).

## First workflow

1. Connect your own Google or Microsoft mail and calendar and open My Day.
2. Compare a prioritized item with its source message, then review a drafted reply before sending.

Open **My Day** (`/api/email/my-day`), **Inbox** (`/api/email/inbox`), **Social** (`/api/email-social/`), **Engage** (`/api/email-social/?view=engage`), **Go Live** (`/api/email-social/?view=live`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `google`, `outlook`, `yahoo`, `twilio`, `facebook`, `meta-business`, `twitter`, `linkedin`, `slack`, `mastodon` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/email-summarizer/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `jarvis-briefings`, `test-catalog`, `app-dependencies`, `memory`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `gmail.googleapis.com`, `www.googleapis.com`, `graph.microsoft.com`, `graph.facebook.com`, `api.twitter.com`, `api.linkedin.com`, `slack.com`, `mastodon.social`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 5 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/email-summarizer/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_email_messages`, `oshal_email_sync`, `oshal_email_social_posts`, `oshal_email_social_settings`, `oshal_email_social_events`, `oshal_email_digests`, `oshal_email_watches`, `oshal_email_watch_hits`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.8.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.10.0`):** Owner-scoped Social desk pipeline summary (`GET /api/email-social/summary`), formula-safe RFC 4180 CSV and JSON native attachment exports (`GET`/`HEAD /api/email-social/posts/export` and `/events/export`) and pure-DOM filter/export toolbar (`1.9.1`), Inbox Mailbox Watches and Security Alerts sheet with zero-LLM Check now and formula-safe CSV alert export (`1.9.0`), strict allowlisted query validation and `HEAD /summary` parity (`1.9.2`), credential-free `GET`/`HEAD` Markdown brief exports (`/posts/export.md` and `/events/export.md`), RFC-9110 `405` (`Allow: GET, HEAD`), token scrubbing and `#deskEmptyClearBtn` recovery (`1.9.3`), 31 canonical pre-read caller-override header refusals across `/api/email-watches` and `home-summary`, explicit SQL `LIMIT` caps, `GET`/`HEAD` watches summary and `hits.{csv,json,md}` exports with `X-Export-Count`, and pure-DOM `#watchesSummaryStrip`, watch/category/search filter toolbar with Clear/`Escape` reset, and `prefers-reduced-motion` (`1.9.4`), plus `ENABLE` and `FORCE ROW LEVEL SECURITY` across all legacy mail, digest, watch and social tables, watch-hit foreign-key cascade and anti-duplication unique indexes, and the normalized `native: relational` `pkg_email_summarizer` schema (`scope_key`-led messages, recipients, sync cursors, digests, watches, watch terms, watch hits, social posts, post channels/variants and `pool.relational` adapter, `1.10.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/email-summarizer/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/email-summarizer/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/email-summarizer.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/email-summarizer/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/email-summarizer/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

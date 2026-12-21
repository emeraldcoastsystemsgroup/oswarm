# Social

Listens to your feeds, surfaces trends, and drafts posts and replies from your input — then publishes to multiple platforms at once (LinkedIn + Facebook + X). AI drafting runs on the comms bot; publishing uses your per-user connector tokens. Human-approved — nothing posts until you click Publish.

Package `social`, version **1.7.7**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/social/oshal-app.yaml).

## First workflow

1. Connect the account on which you intend to work and inspect the Social workspace.
2. Draft a post or reply, review its text and destinations, and inspect the publication result after approving it.

Open **Workspace** (`/api/social/workspace`), **LinkedIn Assistant** (`/api/linkedin-assistant/panel`), **Accounts** (`/utilities`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Intelligent Communication](email-summarizer.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `linkedin`, `twitter`, `meta-business`, `facebook`, `google` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/social/README.md) for feature-specific requirements.

The manifest declares **128–512 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `api.twitter.com`, `api.linkedin.com`, `graph.facebook.com`, `hn.algolia.com`, `techcrunch.com`, `feeds.arstechnica.com`, `www.theverge.com`, `simonwillison.net`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

**Newer server shipments queued for the next public catalog cut (through `1.8.0`):** multi-platform scheduling queue, owner-scoped saved-drafts summary (`GET /api/social/content/drafts/summary`), formula-safe CSV, JSON and Markdown brief attachment exports and draft removal (`1.7.11`–`1.7.13`), owner-scoped Engage Signals summary and CSV/JSON/Markdown brief exports (`GET`/`HEAD /api/social/content/signals/summary`, `/export.csv`, `/export.json`, `/export.md`), control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), OAuth/social token scrubbing, and 100% pure-DOM Engage Signals and Saved drafts network chips and `Clear`/`Escape` triage controls (`1.7.14`), explicit SQL `LIMIT` caps across content/drafts/signals routes and 18-header pre-read caller-override refusal (`1.7.15`), plus `ENABLE` and `FORCE ROW LEVEL SECURITY` across all legacy social tables, `ON DELETE SET NULL` draft-reference cleanup preventing draft-delete foreign-key faults, and the normalized `native: relational` `pkg_social` schema decomposing LinkedIn request briefs and citations into typed `scope_key`-led tables (`1.8.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/social/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `social_content_focus`, `social_content_settings`, `social_content_articles`, `social_content_drafts`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.7.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/social/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/social/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/social.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/social/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/social/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

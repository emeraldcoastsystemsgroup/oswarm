# Marketing Engine

Takes a built Open Swarm product to traffic, users, and revenue: campaign board with stage-gated intake, per-channel consent (explicit opt-in, default OFF), UTM-tagged links, a deterministic metrics scorecard, experiment registry, budget proposals a human approves, and weekly review tickets worked by inline concierge bots only after human approval.

Package `marketing-engine`, version **0.6.11**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-engine/oshal-app.yaml).

## First workflow

1. Create a campaign intake with a measurable goal and inspect its stage requirements.
2. Review drafted content and metrics with each channel initially unarmed; opt in to a specific channel only for the intended publication.

Open **Marketing** (`/api/marketing`), **Content Studio** (`/api/content/studio`), **LinkedIn Assistant** (`/api/linkedin-assistant/panel`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Finance](finance.md) |
| Optional connectors | `linkedin`, `mastodon`, `bluesky`, `resend`, `google`, `google-search-console`, `posthog`, `twitter`, `meta-business` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-engine/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `notifications`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

Manifest scope: `public`. The package declares 11 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-engine/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_marketing_campaigns`, `oshal_marketing_channel_authorizations`, `oshal_marketing_content`, `oshal_marketing_experiments`, `oshal_marketing_budget_ledger`, `oshal_marketing_events`, `oshal_marketing_scorecard_weeks`, `oshal_marketing_run_ledger` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **0.5.8** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `0.6.20`):** caller-scoped read-only campaign portfolio summary (`GET`/`HEAD /api/marketing/campaigns/portfolio-summary`) and native `GET`/`HEAD` formula-safe RFC 4180 CSV and credential-free JSON attachment exports (`/api/marketing/campaigns/export.csv`, `/api/marketing/campaigns/export.json`) with a pure-DOM Campaign Portfolio Summary & Export card on Scorecard (`0.6.18`), credential-free `GET`/`HEAD /api/marketing/campaigns/export.md` Markdown briefs, caller-override and control-character query refusal, RFC-9110 `405` (`Allow: GET, HEAD`), credential redaction, keyboard `.skip-link`, Stage filter (`#pfStage`) and Clear/`Escape` filter reset (`0.6.19`), plus 18-header pre-read caller-override refusal across portfolio and attribution routes, bounded SQL `LIMIT` caps on overview/channels/portfolio reads, NBSP/ZWSP/BOM/NUL CSV neutralization + URL/token scrubbing, `GET`/`HEAD /api/marketing/attribution/roi.md` with `X-Export-Count`, and `#roiDownloadMd`/`#roiClearBtn` (`0.6.20`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-engine/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-engine/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/marketing-engine.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-engine/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/marketing-engine/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

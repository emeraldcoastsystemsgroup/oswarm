# Cloud

Inspect and operate your Google Cloud by chat. Connect GCP at /utilities; the cloud-ops-bot reads your projects/services/instances via your connector token and acts on your behalf (read-only by default). The API-based replacement for gcloud.

Package `cloud`, version **1.3.2**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cloud/oshal-app.yaml).

## First workflow

1. Connect your Google Cloud account and inspect the projects, services or instances it exposes.
2. Begin with a read-only inventory; review the exact resource and authority before an operational action.

Open **Cloud Accounts** (`/apps/cloud/ui/index.html`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | `gcp` |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cloud/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `cloudresourcemanager.googleapis.com`, `cloudbilling.googleapis.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.3.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.3.6`):** Cloud Accounts billing accounts overview, project billing-status and keyword filters, Refresh action, and read-only formula-safe GCP projects CSV attachment export (`GET /api/cloud/gcp/projects/export.csv`); strict query allowlisting (`status`, `q`, `account`), `GET`/`HEAD /api/cloud/gcp/projects/{summary,export.csv,export.json}` with `X-Export-Count` and `Content-Length`, billing-account filter chips, Export JSON link and `Escape`/Clear reset (`1.3.4`); `GET`/`HEAD /api/cloud/gcp/projects/export.md` Markdown billing briefs, RFC-9110 `405` (`Allow: GET, HEAD`), `.skip-link` navigation and clickable billing-status triage chips (`1.3.5`); plus 18 canonical caller-override header refusals across `/home-summary` and `/gcp/projects*`, `MAX_EXPORT_PROJECTS = 200` and `MAX_BILLING_ACCOUNTS = 100` bounds, NBSP/ZWSP/BOM/NUL CSV formula neutralization and provider-key/URL/password scrubbing, `prefers-reduced-motion`, native `download` attributes, and `Escape` filter reset (`1.3.6`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cloud/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/cloud/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/cloud.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cloud/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/cloud/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

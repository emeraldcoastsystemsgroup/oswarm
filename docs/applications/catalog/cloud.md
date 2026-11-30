# Cloud

Inspect and operate your Google Cloud by chat. Connect GCP at /utilities; the cloud-ops-bot reads your projects/services/instances via your connector token and acts on your behalf (read-only by default). The API-based replacement for gcloud.

Package `cloud`, version **1.3.1**, suite `ai-engineering`. This page describes the [November 30 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/cloud/oshal-app.yaml).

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

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/cloud/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `cloudresourcemanager.googleapis.com`, `cloudbilling.googleapis.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data. 

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.2** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/cloud/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oshal-apps/tree/850810a6ea346e57fad8e6b53be8de9c164b53fe/cloud/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audits/cloud.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/cloud/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/cloud/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Payments

Take payments through your own Stripe, Square or PayPal account. Stripe: paste your own Stripe key on the Connections page, then create a Stripe payment page for an amount and a description, see recent payments and refund one; a test key runs in Stripe test mode, a live key is shown as LIVE and every money action asks you to confirm. Square runs a card payment, PayPal sends the customer an invoice.

Package `payments`, version **1.1.6**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payments/oshal-app.yaml).

## First workflow

1. Connect your own supported payment account in Connections.
2. Create a payment page for a small amount and description, then inspect its link and recent-payment record before sharing it.

Open **Payments** (`/api/payments/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `stripe`, `square`, `paypal` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payments/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

Declared server capabilities: `payments`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `api.stripe.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

This snapshot has no separate `authorization.yaml` role catalog. Use the roles and admission controls reported by the installed server; this does not imply anonymous access. Member or platform permissions can still apply.

The package declares 1 migration file; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payments/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_merchant_payments`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.5** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.1.11`):** read-only owner-scoped Recent payments ledger summary (`GET /api/payments/history/summary`) and formula-safe CSV export (`GET /api/payments/history/export.csv`) with provider/mode/search filters (`1.1.8`), owner-scoped `GET`/`HEAD /api/payments/history/export.json` with clickable ledger mode pills (`1.1.9`), native Markdown payment history export (`GET`/`HEAD /api/payments/history/export.md`) with RFC-9110 `405` (`Allow: GET, HEAD`) and credential/PAN redaction (`1.1.10`), plus 19 canonical caller-override header refusals pre-read, control-char/overlength query validation, NBSP/ZWSP/BOM CSV formula neutralization, expanded credential/user-subject scrubbing, bounded `MAX_EXPORT_CHARGES = 200`, `prefers-reduced-motion`, native `download` attributes, and full-toolbar `Escape` filter reset (`1.1.11`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payments/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/payments/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/payments.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payments/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/payments/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

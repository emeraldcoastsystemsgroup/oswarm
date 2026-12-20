# Service Ops

Run local service businesses from lead to paid on one screen. Multi-business configuration (Handyman and Cleaning templates out of the box), voicemail-first call routing with callback alerts, two-way texting with STOP opt-out, Good/Better/Best quotes with configurable trade-scope and tax rules, scheduling with Airbnb/VRBO iCal turnover sync and corridor drive buffers, checklists with handyman cross-sell referrals, 1099 subcontractor vetting and dispatch payouts, and atomic double-entry posting to [Business Ledger](business-ledger.md).

Package `service-ops`, version **1.0.0**, suite `ai-finance`. Admitted to the public native catalog (queued for the next [public catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) snapshot cut; not yet present in the December 17 `38f5f025` snapshot).

## First workflow

1. Install alongside [Business Ledger](business-ledger.md) (`extends: business-ledger`), configure or seed your service business profiles, and capture a lead from voicemail, SMS or manual entry.
2. Build a Good/Better/Best quote, schedule the visit (or sync an Airbnb/VRBO checkout iCal feed), complete room checklists, and issue an invoice or record a payment that posts atomically to Business Ledger.

Open **Service Ops** (`/api/service-ops/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this review |
| --- | --- |
| Required applications | [Business Ledger](business-ledger.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Service Ops Public Links](service-ops-public.md) |
| Optional connectors | `twilio`, `stripe`, `resend` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Check the package notes (`service-ops/README.md`) once the next catalog snapshot publishes for feature-specific connector requirements.

The manifest declares **48–160 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

No model in the loop (T0): every feature of this application is deterministic code (`rating.features: []`).

Declared server capabilities: `application-authorization`, `app-dependencies`, `notify.send`, `package-tools`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

Named roles (`service-ops/authorization.yaml`): `administrator`, `office`, `crew`. These roles have different grants; choose the role that permits the intended operation rather than inferring write or billing access from a visible page.

The authorization catalog declares `service-ops` (own). Inspect its permission and binding tables for the exact scope of reads, crew updates, dispatch offers, quoting, invoicing and payments.

Manifest scope: `person`. The package declares 2 migration files (`migrations/001-service-ops.sql` and `migrations/002-contractors.sql` inside the shared `business-ledger` namespace, with `ENABLE` and `FORCE ROW LEVEL SECURITY` on all 18 tables); review its manifest (`service-ops/oshal-app.yaml`) and migration files for saved records. Declared SQL tables include `svc_businesses`, `svc_staff`, `svc_customers`, `svc_properties`, `svc_leads`, `svc_quotes`, `svc_jobs`, `svc_recurring_plans`, `svc_visits`, `svc_job_materials`, `svc_issues`, `svc_invoices`, `svc_payments`, `svc_timeline`, `svc_comms_opt_outs`, `svc_outbox`, `svc_contractors`, `svc_dispatch_offers`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters.

## Version and verification boundary

This package is **absent from the default installer catalog** and was admitted after the December 17 `38f5f025` snapshot cut. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination and [repositories and compatibility](../../releases-and-compatibility.md) for snapshot cutover status.

**Newer server shipments tracked after the pinned snapshot (through `1.0.3`):** Owner-scoped operations summary (`GET /summary`), 1099 Contractors console tab, search/status filter bars and formula-safe CSV/JSON exports (`GET`/`HEAD /exports/leads`, `/exports/quotes`, `/exports/unpaid`, `/exports/contractors`) with token and document redaction (`1.0.1`), leading-whitespace/NUL/NBSP/ZWSP/BOM CSV formula neutralization, `GET`/`HEAD /summary` `Content-Length` parity, Markdown exports (`format=md`) and `.skip-link`/ARIA Arrow tablist/`Escape` focus restore (`1.0.2`), plus 25 canonical caller-override header refusals, ASCII control-character query rejection, RFC-9110 `405` on all 11 read-only routes, broadened credential scrubbing across CSV/JSON/Markdown exports, ZWNJ/ZWJ formula neutralization, `X-Export-Count`, explicit SQL `LIMIT` caps across all collection reads, explicit `download` attributes on all 12 export anchors, and `Escape` filter reset across all 4 filter bars (`1.0.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares `service-ops/tests/test-lab.yaml` and a pending audit record (`audits/service-ops.json`). Test declarations describe scope rather than a passed run, and the public audit record must be read for its actual status once published; publication is not workflow certification.

[Public catalog repository](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) · [Application product guide](README.md) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

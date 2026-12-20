# Local Growth Engine

Everything a local service business needs to get real phone calls and traction without manual busywork: Google Business Profile location creation and verification tracking, local Twilio number provisioning and live website publishing, targeted Google LSA, Google Search and Meta local ad blueprints gated by owner budget approvals, local 1099 crew recruiting ads, NAP citations, B2B property-manager outreach, printable flyers and channel ROAS.

Package `local-growth`, version **1.0.0**, suite `ai-productivity`. Admitted to the public native catalog (queued for the next [public catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) snapshot cut; not yet present in the December 17 `38f5f025` snapshot).

## First workflow

1. Install alongside [Business Ledger](business-ledger.md) and [Service Ops](service-ops.md) (`extends: business-ledger`), then configure or seed a service-area business profile in Local Growth Engine.
2. Review generated Google Business Profile payloads, queued phone or ad budget briefs in Cockpit Approvals (zero autonomous spend), NAP citations, outreach sequences and channel ROAS metrics before publishing.

Open **Local Growth** (`/api/local-growth/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this review |
| --- | --- |
| Required applications | [Business Ledger](business-ledger.md), [Service Ops](service-ops.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | `cloudflare`, `twilio`, `resend`, `facebook`, `meta-business`, `google`, `google-search-console`, Google Business Profile / Local Services connectors |

An optional connection can be essential to a particular feature even when the package itself installs without it. Check the package notes (`local-growth/README.md`) once the next catalog snapshot publishes for feature-specific connector requirements.

The manifest declares **48–160 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

No model in the loop (T0): every feature of this application is deterministic code (`rating.features: []`).

Declared server capabilities: `application-authorization`, `app-dependencies`, `notify.send`, `package-tools`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

Named roles (`local-growth/authorization.yaml`): `administrator`, `growth-viewer`. These roles have different grants; choose the role that permits the intended operation rather than inferring write or approval access from a visible page.

The authorization catalog declares `local-growth` (own). Inspect its permission and binding tables for the exact scope of reads, edits, spend approvals and scheduled pulse checks.

Manifest scope: `person`. The package declares 1 migration file (`migrations/001-local-growth.sql` inside the shared `business-ledger` namespace, with `ENABLE` and `FORCE ROW LEVEL SECURITY` on all 6 tables); review its manifest (`local-growth/oshal-app.yaml`) and migration file for saved records. Declared SQL tables include `growth_gbp_locations`, `growth_gbp_content`, `growth_phone_orders`, `growth_ad_campaigns`, `growth_citations`, `growth_outreach_targets`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters.

## Version and verification boundary

This package is **absent from the default installer catalog** and was admitted after the December 17 `38f5f025` snapshot cut. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination and [repositories and compatibility](../../releases-and-compatibility.md) for snapshot cutover status.

**Newer server shipments tracked after the pinned snapshot (through `1.0.3`):** Owner-scoped traction summary (`GET /summary`), filter-synced formula-safe CSV and JSON exports (`GET`/`HEAD /exports/campaigns`, `/exports/citations`, `/exports/outreach`) and responsive filter toolbars (`1.0.1`), strict allowlisted query validation, `HEAD /summary` parity, Markdown brief exports (`format=md`), clickable channel/business summary chips and `.skip-link`/Clear filters UX (`1.0.2`), plus 19 canonical caller-override header refusals, ASCII control-character query rejection, RFC-9110 `405` on all 13 read-only routes, DEL formula safety and URL/provider-key scrubbing, `X-Export-Count`, explicit SQL `LIMIT` caps, explicit `download` attributes, inline Clear filters, `Escape` filter reset, and `<th scope="col">` (`1.0.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares `local-growth/tests/test-lab.yaml` and a pending audit record (`audits/local-growth.json`). Test declarations describe scope rather than a passed run, and the public audit record must be read for its actual status once published; publication is not workflow certification.

[Public catalog repository](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) · [Application product guide](README.md) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Service Ops Public Links

Customer-facing read views for [Service Ops](service-ops.md) quotes, invoices and cleaning visit photo reports over unguessable 256-bit links, without requiring a customer login.

Package `service-ops-public`, version **1.0.0**, suite `ai-finance`. Admitted to the public native catalog (queued for the next [public catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) snapshot cut; not yet present in the December 17 `38f5f025` snapshot).

## First workflow

1. Install alongside [Business Ledger](business-ledger.md) and [Service Ops](service-ops.md) (`extends: business-ledger`).
2. Generate a quote, invoice or completed visit report in Service Ops and share its 256-bit token link (`/api/service-ops-public/:token/quote`, `/invoice`, or `/visit-report`) so the customer can view it without signing in.

Read-only token links live under `/api/service-ops-public/:token/*`. Paths are relative to your own server.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and verify readiness before sharing customer links.

| Requirement | Declaration at this review |
| --- | --- |
| Required applications | [Business Ledger](business-ledger.md), [Service Ops](service-ops.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

Check the package notes (`service-ops-public/README.md`) once the next catalog snapshot publishes for deployment details.

The manifest declares **24–64 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

No model in the loop (T0): every feature of this application is deterministic code (`rating.features: []`).

Declared server capabilities: `app-dependencies`, `package-anonymous-routes`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

This companion package intentionally declares no user role catalog (`authorization.yaml`): its customer-facing endpoints are exact `GET` `anonymousRoutes` gated by 256-bit unguessable per-record tokens (`/:token/quote`, `/:token/invoice`, `/:token/visit-report`), while readiness stays service-authenticated (`/_smoke`).

Manifest scope: `person`. The package declares no standalone SQL migrations; it reads `service-ops` records inside the shared `business-ledger` namespace (`extends: business-ledger`).

Before uninstalling, read App Loader's dependency and data impact. Removing this companion disables customer token links without altering underlying Service Ops or Business Ledger records.

## Version and verification boundary

This package is **absent from the default installer catalog** and was admitted after the December 17 `38f5f025` snapshot cut. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination and [repositories and compatibility](../../releases-and-compatibility.md) for snapshot cutover status.

**Newer server shipments queued for the next public catalog cut (through `1.0.3`):** hardened anonymous 256-bit token routes with `Cache-Control: private, no-store`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `X-Robots-Tag: noindex`, strict HTML CSP, fail-closed format and download query validation (`1.0.1`), canonical caller-override header refusal, zero-oracle `404` on invalid/missing tokens, explicit `HEAD` anonymous routes with UTF-8 `Content-Length` parity across HTML/JSON/CSV/Markdown downloads, formula-safe CSV cells, secret scrubbing, and `>= 44px` skip-link/download controls (`1.0.2`), plus pre-read RFC-9110 `405 Method Not Allowed` (`Allow: GET, HEAD`), ASCII control-character query rejection, explicit SQL `LIMIT 1` bounds on all three token queries, DEL/ZWNJ/ZWJ formula safety and broadened credential scrubbing, explicit `download` filenames on HTML links, and `X-Export-Count` on exports (`1.0.3`).

The package declares `service-ops-public/tests/test-lab.yaml` and a pending audit record (`audits/service-ops-public.json`). Test declarations describe scope rather than a passed run, and the public audit record must be read for its actual status once published; publication is not workflow certification.

[Public catalog repository](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) · [Application product guide](README.md) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

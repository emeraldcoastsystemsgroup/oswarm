# Business Advocate

Keep your Swarm grinding on a real goal without drifting or spending money without you. Holds one charter and stage gates, shares a workspace across agents, wakes on a cycle to check progress and stuck/drift limits, queues unbiased spend and decision briefs in Cockpit Approvals ($0 autonomous spend), and writes grounded executive reports.

Package `advocate`, version **1.0.0**, suite `ai-productivity`. Admitted to the public native catalog under Option B (queued for the next [public catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) snapshot cut; not yet present in the December 17 `38f5f025` snapshot).

## First workflow

1. Create or seed a goal charter with stage gates and exit criteria in Business Advocate.
2. Add workspace tasks or evidence, run a deterministic wake cycle (`advocate_run_cycle` or the 30-minute `advocate-heartbeat` schedule), and review any pending spend or gate briefs in Cockpit Approvals before approving.

Open **Business Advocate** (`/api/advocate/`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this review |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

Check the package notes (`advocate/README.md`) once the next catalog snapshot publishes for feature-specific usage details.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

No model in the loop (T0): every feature of this application is deterministic code (`rating.features: []`).

Declared server capabilities: `application-authorization`, `app-dependencies`, `notify.send`, `package-tools`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

Named roles (`advocate/authorization.yaml`): `administrator`, `observer-viewer`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `advocate` (own), with HTTP, tool (`advocate_charters`, `advocate_approvals`, `advocate_run_cycle`), and scheduled job (`advocate-heartbeat`) bindings. Inspect its permission and binding tables for the exact scope of a read, wake cycle, approval decision or report.

Manifest scope: `person`. The package declares 1 migration file (`migrations/001-advocate.sql` with `ENABLE` and `FORCE ROW LEVEL SECURITY`); review its manifest (`advocate/oshal-app.yaml`) and migration file for saved records. Declared SQL tables include `advocate_charters`, `advocate_gates`, `advocate_workspace_items`, `advocate_cycles`, `advocate_briefs`, `advocate_swarm_requests`, `advocate_reports`.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, and destructive data removal are separate operations. Back up work that matters.

## Version and verification boundary

This package is **absent from the default installer catalog** and was admitted after the December 17 `38f5f025` snapshot cut. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination and [repositories and compatibility](../../releases-and-compatibility.md) for snapshot cutover status.

**Newer server shipments tracked after the pinned snapshot (through `1.1.3`):** Owner-scoped portfolio summary (`GET /summary`), workspace search/kind/status filter toolbar, filter-synced formula-safe CSV/JSON exports (`GET`/`HEAD /exports/charters` and `/charters/:id/exports/workspace`) and `HEAD`/`no-store` hardening (`1.1.1`), building on custom charter creation with `$0` autonomous spend invariant, pending brief queue and owner approval decisions (`1.1.0`), strict allowlisted query validation, `HEAD /summary` parity, Markdown brief exports (`format=md`), clickable workspace kind chips and `.skip-link`/`Escape` focus restore (`1.1.2`), plus 19 canonical caller-override header refusals, ASCII control-character query rejection, RFC-9110 `405` on read-only routes, DEL formula safety and URL/provider-key scrubbing, `X-Export-Count`, explicit SQL `LIMIT` caps, explicit `download` attributes, inline Clear filter, `Escape` filter reset, and `<th scope="col">` (`1.1.3`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares `advocate/tests/test-lab.yaml` and a pending audit record (`audits/advocate.json`). Test declarations describe scope rather than a passed run, and the public audit record must be read for its actual status once published; publication is not workflow certification.

[Public catalog repository](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) · [Application product guide](README.md) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

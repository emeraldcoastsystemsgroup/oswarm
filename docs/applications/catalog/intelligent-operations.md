# Intelligent Operations

Watch monitored installations and recorded server health: last-heard times, firing alerts, and healthy, degraded or unknown assets. Inspect source-owned telemetry, recorded topology and incident work in an operator workspace. Stored-query filtering, noise reduction and bounded evidence packets support accountable RCA investigation and review. A separately configured personal Kubernetes connection enables current pod inspection, logs and reviewed commands; the evidence-only analysis bot receives selected results and no cluster credential. Report acceptance does not establish verified recovery. A generated response (remediate.sh, verify.sh, rollback.md, verify.md) can be approved as exact artifacts for one exec on one observed pod through that same personal connection, then verified against a resolved signal before the canonical ticket is updated. Four monitoring desks over the same pipeline, App Ops, Sec Ops, Platform Ops and Dev Ops, each with its own alert rules, alert topic and role: what is firing in security, in the platform, in the applications or in releases.

Package `intelligent-operations`, version **1.9.23**, suite `ai-engineering`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/oshal-app.yaml).

## First workflow

1. Open Overview and inspect the source and last-heard time of a monitored installation.
2. Follow a firing alert into recorded telemetry, topology or incident work; distinguish missing/stale data from healthy assets and review operator actions separately.

Open **Overview** (`/api/intelligent-operations/app#overview`), **App Ops** (`/api/intelligent-operations/app#app-ops`), **Sec Ops** (`/api/intelligent-operations/app#sec-ops`), **Platform Ops** (`/api/intelligent-operations/app#platform-ops`), **Dev Ops** (`/api/intelligent-operations/app#dev-ops`), **Systems** (`/api/intelligent-operations/app#systems`); see the manifest for all 18 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/README.md) for feature-specific requirements.

The manifest declares **192–768 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `application-authorization`, `experience`, `app-dependencies`, `test-catalog`, `notify.send`, `connector.read.kubernetes`, `connector.read.splunk`, `connector.read.jira`, `connector.read.gitlab`, `connector.read.servicenow`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/authorization.yaml): `reader`, `operator`, `ops-app`, `ops-security`, `ops-platform`, `ops-release`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `application` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 31 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `operations_deliveries`, `operations_delivery_attempts`, `operations_processing`, `operations_topology_scans`, `operations_topology_decisions`, `operations_policies`, `operations_policy_bindings`, `operations_filter_decisions` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.9.1** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.10.0`):** Owner-scoped investigations summary (`GET`/`HEAD /investigations/summary`), formula-safe RFC 4180 CSV and credential-free JSON native exports (`GET`/`HEAD /investigations/export.{csv,json}`) and DOM-only RCA library export toolbar bound under existing `app.open` (`1.9.25`); strict query pollution rejection (`400`), leading-whitespace/NUL/BOM CSV formula neutralization, `GET`/`HEAD` Markdown RCA brief export and pure-DOM `.skip-link`/`Escape`/Clear filters polish (`1.9.26`); 30-header pre-read `403` caller-override refusals (zero SQL), RFC-9110 `405` (`Allow: GET, HEAD`), control-character query refusal, expanded PEM/JWT/URL credential scrubbing, explicit SQL `LIMIT` caps and `role="group"` export action semantics (`1.9.27`); plus explicit literal `ENABLE` and `FORCE ROW LEVEL SECURITY`, composite `ON DELETE CASCADE` foreign keys and natural anti-duplication unique indexes across all 34 `operations_*` tables alongside the 35-table `native: relational` `pkg_intelligent_operations` [relational PostgreSQL package store](../relational-package-store.md) schema and `pool.relational` adapter (`1.10.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/intelligent-operations.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

For Operations, distinguish observed monitoring health from automatic root-cause/fix execution. Missing or stale telemetry must not be presented as healthy.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/intelligent-operations/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Intelligent Career

Search employers' public job feeds, score selected recent openings against your private career profile, and save jobs to your board. Move a selected job to your submission queue, choose any other experience to include, generate and review its résumé and cover letter, then approve submission. Prepare for interviews after submitting. Track recorded applications and matching email updates in your private workspace. Your main résumé is one record: edit it as a Word document on the My résumé page or job by job on Work history, and each shows what the other saved. Work history also holds your expanded experience: the client engagements you did under each job, and your client accounts. One concierge on every page, and through Jarvis, reads and changes anything in Career for you: your saved jobs and applications, your résumé and work history, your settings, the companies you want and your recruiters. A change to your résumé, and anything that spends or sends, waits for your approval, with Undo. The Download my data page lists every role, bullet, skill and history record Career keeps for you, with Download and Print.

Package `career-hunter`, version **1.86.4**, suite `ai-knowledge`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-hunter/oshal-app.yaml).

## First workflow

1. Complete your career record and job preferences, then search and save a relevant opening to My jobs.
2. Review the job's prepared documents and submission activity; approve the specific application before a connected device acts.

Open **Home** (`/api/career-hunter/home`), **Career Review** (`/api/career-hunter/review`), **Find jobs** (`/api/career-hunter/search-ui`), **My jobs** (`/api/career-hunter/board-native`), **Submission activity** (`/api/career-hunter/submissions`), **Recruiters** (`/api/career-hunter/recruiters-ui`); see the manifest for all 16 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Portrait Studio](portrait-studio.md), [AI Office](presentations.md), [Social](social.md) |
| Optional connectors | `anthropic`, `firecrawl`, `google`, `twilio` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-hunter/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `package-tools`, `specialist-context`, `test-catalog`, `graph`, `notifications`, `app-dependencies`, `application-authorization`, `signed-package-callbacks`, `experience-roles`, `experience`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `*.myworkdayjobs.com`, `*.fa.oraclecloud.com`, `*.fa.us2.oraclecloud.com`, `*.fa.us6.oraclecloud.com`, `*.fa.ocs.oraclecloud.com`, `api.smartrecruiters.com`, `gmail.googleapis.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-hunter/authorization.yaml): `member`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `career` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

The package declares 22 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-hunter/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `career_hunter_tenants`, `career_hunter_applications`, `career_digest_settings`, `career_score_settings`, `career_automation_settings`, `career_user_targets`, `career_companies`, `career_postings` (see migrations for the rest).

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.58.0** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `1.110.0`):** assisted-run and mail-check reliability updates (`1.87.0`–`1.91.1`: persisted unread posting notes, pre-refusal zero-write guards, legacy Mobile retirement, complete `kernelWriteRule` audit, bounded zero-PII unknown-page `seen` context and `CareerPendingWrites` mid-retry coalescing protection), active engine run surfacing with Cancel run and worker-status visibility on My jobs (`1.91.2`), an owner-scoped searchable and filterable Application tracking ledger with native `GET`/`HEAD /applications/lifecycle/export` CSV and JSON exports (`1.91.3`), a pure-DOM Failed applications triage toolbar (`#dgToolbar`, **Blocked by CAPTCHA** chip, and native `GET`/`HEAD /didnt-go-through/export` CSV/JSON attachments) and complete static script registration (`1.91.4`–`1.91.5`), bounded concierge facts read preventing large-store timeouts (`1.91.6`), detached concurrent résumé and cover-letter runs (up to `CAREER_HUNTER_MAX_DOCUMENT_RUNS`, default 3) executing on private file copies with three-way merge commit via `POST /runs/commit` (`1.94.0`), a unified server-side résumé generation queue (`POST /jobs/:id/generate` returning `202` when busy, bulk `POST /generation-queue`, and `POST /regenerate/advance`) so single and bulk tailored runs queue without blocking Prepare application (`1.98.0`), deleted-job restoration from history (`career-undo-delete.js`, `career_database` history view, and the `career_restore_job` concierge tool, `1.99.0`), direct-opportunity intake (`career_job_add` / `POST /jobs`) and full recruiter contact fields (`1.100.0`), nightly closed-posting archival (`POST /history/sweep` moving up to 200 never-sent closed jobs to History) and the job-page questions/resubmit panel (`1.101.0`), the `career-posting-reads` schedule fetching job posting pages marked details-needed over reviewed egress hosts (`1.102.0`), compact header, instant `0 ms` cached stage tabs, unified collapsible **Running jobs** bar across the three queues, and per-job résumé queue cancellation via `POST /api/career-hunter/regenerate/cancel-job` (`1.103.0`), full **Submit with Orbit** assisted-application execution (`1.104.0`), detaching-kernel résumé queue take-status reporting (`1.105.0`), parallel résumé queue execution writing up to 3 jobs concurrently (`1.106.0`), expanded ATS verification-code sender domain profiles across eight platforms, non-blocking multi-job resubmit modal, row Play queue-position badges and post-approval `409` tolerance (`1.107.0`), and the [relational PostgreSQL requisition spine](../relational-package-store.md) (`1.108.0`–`1.110.0`: read-only master requisitions, `career_user_reqs` permanent `suppressed_from_matching` + `canonical_req_fingerprint` deletion/repost tombstones, composite `(scope_key, req_id)` versioned documents, zero-raw-OTP application emails, mandatory req-linked interviews, sub-10 ms `FOR UPDATE SKIP LOCKED` async regenerate/submission/posting-read queues, idempotent `GET`/`POST /cutover/backfill` receipts, and the `native: relational` `pkg_career_hunter` schema and `pool.relational` adapter under Forced RLS). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares tests/test-lab.yaml. Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-hunter/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/career-hunter.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-hunter/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/career-hunter/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

# Relational package store and anti-replication spine

Store packages that maintain high-volume or concurrent per-person records can declare native
relational PostgreSQL migrations instead of storing whole collections as JSON documents or
copying per-person file directories on every write.

## Declaring a relational migration

A package opts a forward SQL file into its dedicated PostgreSQL schema by listing the file in
`migrations:` and marking it `native: relational` in `nativeMigrations:` inside `oshal-app.yaml`:

```yaml
migrations:
  - migrations/relational/001-my-application-relational.sql

nativeMigrations:
  - id: migrations/relational/001-my-application-relational.sql
    native: relational
    reason: Normalized per-person relational tables walled under kernel Forced RLS.
```

Each shipped relational migration is immutable: `oshald` records a SHA-256 receipt of the exact
file bytes and refuses startup or reload if an already-applied migration changes in place. Schema
evolution always ships as a new numbered migration file.

## Dedicated package schema, least-privilege roles and Forced RLS

For a package `<name>`, `oshald` derives and owns three isolated PostgreSQL identifiers that the
package itself cannot choose or override:

- **Schema `pkg_<name>`**, owned by **`oshal_pkgown_<name>`** (`NOLOGIN NOBYPASSRLS`).
- **Runtime role `oshal_pkgrt_<name>`** (`NOLOGIN NOBYPASSRLS`), granted `USAGE` on `pkg_<name>`
  and `SELECT, INSERT, UPDATE, DELETE` on tables in `pkg_<name>`, with zero privileges on other
  package schemas or kernel tables.
- **Forced row-level security (`oshal_scope`)**: after applying each relational migration, the
  kernel enables **and forces** row-level security (`ENABLE ROW LEVEL SECURITY` and
  `FORCE ROW LEVEL SECURITY`) on every table in `pkg_<name>`, sets `scope_key` to default to
  `current_setting('oshal.scope_key')`, and enforces `USING` and `WITH CHECK` equality against
  the admitted caller's `scope_key` (`tenant:issuer:subject`).

### Required schema invariants

`oshald` admits only `CREATE TABLE`, `CREATE [UNIQUE] INDEX` (`btree`, `gin` or `hash`,
non-concurrent), column/constraint `ALTER TABLE`, `DROP TABLE`, `DROP INDEX` and `COMMENT`
statements inside a `native: relational` file, and verifies that:

1. Every table name is unqualified and does not use reserved `pg_*`, `oshal_*` or
   `information_schema` prefixes.
2. Every table declares `scope_key text NOT NULL`.
3. Every `PRIMARY KEY`, `UNIQUE` constraint, `CREATE UNIQUE INDEX` and intra-schema composite
   `FOREIGN KEY` leads with `scope_key` as its first column so uniqueness collisions cannot leak
   key existence across people or tenants.
4. No views, procedural `DO $$` blocks, functions, triggers, custom policies or `GRANT`/`REVOKE`
   statements appear in the relational migration file.

For legacy `public`-schema migrations retained alongside relational schemas (`native: skip`),
every row-secured table must likewise declare both `ENABLE ROW LEVEL SECURITY` and
`FORCE ROW LEVEL SECURITY` so table-owner roles are never exempt from row policies, decompose
un-indexed JSONB arrays into typed child tables with explicit foreign keys, and enforce
anti-duplication unique indexes on natural business keys.

## Transactional runtime queries (`pool.relational`)

At request time, `ctx.pool.relational` exposes two methods backed by `pkg_<name>`:

- `pool.relational.query(text, values, options)` — runs one admitted `SELECT`, `INSERT`,
  `UPDATE` or `DELETE` statement in a kernel-managed transaction under `oshal_pkgrt_<name>` with
  `search_path` locked to `pkg_<name>, pg_catalog`.
- `pool.relational.batch(statements, options)` — runs up to 256 admitted statements atomically in
  one transaction.

HTTP `GET`/`HEAD` reader admissions always execute inside a PostgreSQL `READ ONLY` transaction.
Runtime `INSERT` statements omit `scope_key` from their column list so PostgreSQL stamps the
admitted caller's exact `scope_key` through the column `DEFAULT`, while `ON CONFLICT (scope_key, ...)`
targets the `scope_key`-led primary or unique key. Function calls are restricted to an
allowlisted pure/aggregate PostgreSQL set that excludes `set_config`, `current_setting`, role
changes and advisory locks.

## Row-level concurrency and Career's requisition spine

Moving active per-person state to row-locked PostgreSQL tables removes whole-folder copy-on-write
staging and `.request-lock` contention: concurrent actions update distinct rows in milliseconds
instead of returning HTTP `409` busy refusals while background document generation or assisted
browser runs are active.

Intelligent Career (`career-hunter`) illustrates the normalized master-versus-user relational
pattern:

1. **Read-only master requisitions (`career_master_reqs` / `career_user_master_reqs`):** Public
   employer openings are normalized and fingerprinted (`canonical_req_fingerprint`) across feeds
   without allowing any user's save, dismissal or deletion to mutate shared master postings.
   Private recruiter or email leads use user-sourced visibility scoped strictly to the person who
   added them.
2. **Per-person requisition spine and anti-replication tombstones (`career_user_reqs`):** Each
   person's relationship to a requisition lives in `career_user_reqs` (`PRIMARY KEY (scope_key, req_id)`).
   Deleting, dismissing or submitting an application records a permanent tombstone
   (`suppressed_from_matching = true` plus `canonical_req_fingerprint`) and cancels open queue
   entries for that requisition. Both the original `req_id` and future multi-feed or reposted
   openings carrying the same `canonical_req_fingerprint` are excluded before match and board
   pagination, and reappear only if the person explicitly chooses **Restore** from History.
3. **Requisition-anchored child records:** Tailored résumé and cover-letter versions
   (`career_user_req_documents`), inbound and outbound application mail (`career_user_req_emails`,
   with raw one-time verification bodies stripped via `CHECK (email_kind <> 'otp_meta' OR body_clean IS NULL)`),
   scheduled interviews (`career_user_req_interviews`) and form questions
   (`career_user_req_questions`) all reference the parent requisition through composite
   `(scope_key, req_id)` foreign keys.
4. **Sub-10 ms non-blocking queues:** Tailored document generation (`career_user_doc_queue`),
   browser and Orbit submission runs (`career_user_submit_runs` and `career_user_submit_steps`,
   with partial unique active-work indexes preventing double-click duplicates), and employer
   detail fetches (`career_user_posting_read_queue`) enqueue in single-row inserts and claim work
   through lease-bounded `FOR UPDATE SKIP LOCKED` updates, verified per person through idempotent
   `/cutover/backfill` receipts (`career_user_relational_backfill`).

## Adopted relational package schemas and bounded blob/RAG decomposition

Across the public application catalog, relational package schemas pair normalized `scope_key`-led
tables in `pkg_<name>` with bounded disk-blob and chunked-text discipline so no single PostgreSQL
row grows without bound:

- **Finance, trading and communication ledgers:** [Intelligent Trades](catalog/trading.md) (`1.64.0`,
  `pkg_intelligent_trades`), [Kalshi](catalog/kalshi.md) (`1.11.0`, `pkg_kalshi`),
  [Intelligent Communication](catalog/email-summarizer.md) (`1.10.0`, `pkg_email_summarizer`),
  [Finance](catalog/finance.md) (`1.10.0`, `pkg_finance`),
  [Business Ledger](catalog/business-ledger.md) (`1.5.0`, `pkg_business_ledger`), and
  [Social](catalog/social.md) (`1.8.0`, `pkg_social`) enforce literal `ENABLE` and
  `FORCE ROW LEVEL SECURITY` plus natural anti-duplication unique indexes on legacy `public`
  tables alongside normalized `native: relational` schemas and `pool.relational` adapters.
- **Operations, classroom rosters and decomposed RAG chunks:**
  [Intelligent Operations](catalog/intelligent-operations.md) (`1.10.0`,
  `pkg_intelligent_operations`, 35 `scope_key`-led tables plus literal Forced RLS across all 34
  `operations_*` tables), [Little Monsters](catalog/little-monsters.md) (`1.11.0`,
  `pkg_little_monsters`, 39 `scope_key`-led tables with 71 composite `scope_key`-led foreign keys,
  `<= 64 KiB` classroom RAG chunks, and literal Forced RLS across all 36 `lm_*` tables), and
  [Print Ingest](catalog/print-ingest.md) (`0.6.0`, `pkg_print_ingest`, 7 `scope_key`-led tables
  plus literal Forced RLS on `print_intake` and `print_intake_rule`, decomposing
  `native_rag_collections` mega-rows into normalized collection, document, and `<= 32 KiB` chunk
  rows well below `4 MiB`).
- **Disk-blob and local-SQLite metadata projection:** [Ambient Recall](catalog/person-model.md)
  (`1.3.0`, `pkg_person_model`, 6 tables with `fact_norm` and `name_norm` anti-duplication unique
  constraints), [Smart Home](catalog/home.md) (`1.10.0`, `pkg_home`, 13 tables excluding connector
  secrets and binary snapshots), [Spaces](catalog/spaces.md) (`0.12.0`, `pkg_spaces`, 5 metadata
  tables keeping `.ply`/`.splat` geometry on disk), [Phone & Device Control](catalog/phone-control.md)
  (`1.22.0`, `pkg_phone_control`, 10 metadata tables keeping screenshots, recordings, and file
  transfers on disk), [Audio Studio](catalog/audio.md) (`1.4.0`, `pkg_audio`, 6 tables with
  primary-read/dual-write repository wiring while raw WAV/MP3 media stays in `BlobStore` on disk),
  and [Motion Studio](catalog/motion-studio.md) (`0.5.0`, `pkg_motion_studio`, 11 metadata tables
  projecting composition revisions, asset descriptors, render jobs, and transfers while binary
  footage and rendered outputs remain on disk).

Related: [authority and data](../architecture/security-and-data.md),
[application contract](../architecture/application-contract.md),
[application authoring](authoring.md),
[Intelligent Career](catalog/career-hunter.md).

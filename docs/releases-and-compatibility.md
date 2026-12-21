# Repositories, published components and compatibility

oswarm has separate server, application and computer-companion releases. This
page identifies their roles, the published installer defaults observed on
**November 30, 2026**, and newer published companion and shipped application
milestones as of **December 21, 2026**. Read the
[actual release validation](release-validation-2026-11-30.md) for the isolated
installer, native-example and published Orbit protocol results. The linked
installer locks and release notes remain the authorities for the version you
install.

## Which repository to use

| Repository | Purpose | Start here when you want to |
| --- | --- | --- |
| [oswarm](https://github.com/emeraldcoastsystemsgroup/oswarm) | Current public distribution: installers, templates and documentation. | Understand the product, install a server or operate it. |
| [oswarm-apps](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) | Public native catalog with reviewed package snapshots and an hourly host publisher. | Browse applications, read native authoring docs or inspect package code. |
| [oswarm-releases](https://github.com/emeraldcoastsystemsgroup/oswarm-releases) | Release downloads and checksum files. | Download the specific companion release and platform asset you need. |

The current kernel source and application development source are maintained
privately. Public application publication exports selected source into its own
repository history; it does not publish the private kernel or development
history. A recent catalog snapshot can still contain historical documentation.

The public native catalog carries its own sanitized snapshot history. For
installation, use the catalog and commit in the installer’s release record.

Read the [Git and catalog strategy](git-and-catalog-strategy.md) for how source
changes become public snapshots and how a reviewed snapshot becomes an installer
default. Those are separate publication decisions.

Technical identifiers such as `oshal-app.yaml`, `oshald` and `OSHAL_*` remain in
use. Their spelling alone does not identify an old runtime. References to the
legacy core's source CLI or in-process loader need to be distinguished from the
native runtime's application contracts.

## Published references at this review

| Component | Recorded reference | Meaning |
| --- | --- | --- |
| Default server image | `0.7.1`, pinned by digest in [image-release.env](../install/docker/image-release.env) | The image selected by the default installer. |
| Default catalog | [`ecfc2d8386ba09ca79c49d487caeff65d3ceb9ec`](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/ecfc2d8386ba09ca79c49d487caeff65d3ceb9ec), the applications as of November 12 | The catalog selected by [install.sh](../install/install.sh) and [install.ps1](../install/install.ps1). |
| Public catalog main | [December 19 snapshot `10e51287`](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/10e51287a1c2a7fd3475ff74134ea958346a2667) (**94 public packages**, exported from `b34023f56` with GitHub Actions disabled; preceded by [December 17 snapshot `81d5b589`](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/81d5b5896c90672eed5f342012d2d3393308aab3) and [`38f5f025`](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e), which the catalog guide pins) | Newer source snapshots on `oswarm-apps` `main`. They do not replace the installer's selected catalog. |
| Public Orbit download (Windows x64) | [Orbit 0.9.4](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.9.4) | Current Windows x64 companion release (`3ef7606d6f38`: NSIS installer, portable ZIP, npm tarball, Orbit Browser `0.16.35` Chrome/Firefox packages, and `SHA256SUMS.txt`) adding live Word Moon editing and fixed `orbit-uia.exe`, ended-run Orbit Browser `0.16.35` tab cleanup, the Windows Blender add-on bridge, parallel two-pass screen reading, and shell-line cursor/marks visibility fix. |
| Public Orbit download (Linux / npm) | [Orbit 0.7.40](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.7.40) | Linux companion packages and npm archive published November 17. This does not certify it with every server/catalog combination. |

For example, the installer's catalog contains Scene Studio **0.4.4**;
the December 17 snapshot contains **0.4.13**. Shipped application versions on
active servers also move ahead of the public catalog snapshot between snapshot
cuts—including **Create 1.20.38** (`29/29 = 100%` Create tool parity: Spot Heal/Clone
Stamp retouching, Skew/Perspective/Warp transforms, one-action background removal,
selections as a tool, PDF 1.4/PSD/WebP exports, custom fonts, touch pinch-zoom/pan,
approval-held generative region editing and canvas expansion, curated CC0 1.0 stock
images with attribution, consent-gated visual readability inspection, and project catalog summary with CSV/JSON/Markdown exports),
**Payroll 2.4.38** (`51/51` all 50 US states + DC withholding and quarterly returns,
515 verified 2026 local/transit/OPT/LST/SDI/PFML jurisdictions across CO, DE, IN, MD,
MI, MO, NY, WV, OR, OH, PA, KY and AL, statutory garnishment waterfall preview, isolated
read-only Employee Self-Service, and Annual Employer Tax Reconciliation with Form
941/W-3 CAWR tie-out, Form 940 FUTA + Schedule A and native CSV export), **AI Office
(`presentations`) 2.20.31** (full-screen Slide Presenter Mode with speaker notes,
next-slide preview, timer, 80 Excel workbook formula functions including `XLOOKUP`, `VLOOKUP`,
`INDEX`/`MATCH`, `SUMIFS`/`AVERAGEIFS`/`SUMPRODUCT` and `NETWORKDAYS`, round-trip Markdown `.md` Word
document import/export, and formula-safe RFC 4180 CSV/TSV workbook import/export), **PDF Workbench 0.4.13** (drag-and-drop and touch Page
Organization, CCW/CW 90° rotation, positional source-page insertion, full-document
interactive text search, annotations summary, Clear/`Escape` triage and native annotations CSV/JSON/Markdown exports),
**Calendar Preparation 1.7.3** (RFC 5545 `.ics`, CSV,
JSON and Markdown agenda exports, owner-scoped schedule summary, interactive source
chips, skip-link navigation, 29-header pre-read guards, conflict detection
and free/busy open-slot finder), **Smart Home 1.10.0** (13-table `native: relational` `pkg_home` schema and `pool.relational` adapter excluding connector secrets and binary snapshots, pure-DOM category/room filters, Clear/`Escape` resets,
per-person inventory summary, 18-header guards, bounded caps, CSV/diagnostics JSON/inventory Markdown/Operations Guide Markdown exports
and note removal), **Feeds 1.3.3** (interactive channel/mood/keyword triage,
channel and top-voices summaries, pure-DOM SVG timeline and clickable Top voices filters, `Escape`/Clear reset and
message/channel/voices CSV, JSON and Markdown brief exports), **Life 1.1.3**
(Life Desk Overview launcher, 36-header pre-read guards, RFC-9110 `405`/`HEAD` parity, clickable readiness chips and CSV/JSON/Markdown directory
exports), **Spotify 1.2.3** (pure-DOM explicit/taste chips, Clear/`Escape` triage, 26-header pre-read guards, taste profile editor,
library summary and playlists/Top Tracks/offline Taste Notes CSV, JSON and Markdown brief exports),
**Get a Ride (`rides`) 1.6.3** (Trips history search/filter, 1-tap frequent
destination and ride-type chips, `Escape`/Clear triage reset, fare-estimate and destinations summaries, 26-header pre-read guards, and Trips/Destinations CSV, JSON and Markdown brief
exports), **Intelligent Career (`career-hunter`) 1.110.0** (`native: relational` `pkg_career_hunter` schema and `pool.relational` adapter under Forced RLS, relational requisition spine with read-only master requisitions, `career_user_reqs` permanent `suppressed_from_matching` + `canonical_req_fingerprint` deletion/repost tombstones, composite `(scope_key, req_id)` versioned documents, zero-raw-OTP application emails, mandatory req-linked interviews, sub-10 ms `FOR UPDATE SKIP LOCKED` async regenerate/submission/posting-read queues, idempotent `GET`/`POST /cutover/backfill` receipts, expanded ATS verification-code sender profiles, non-blocking multi-job resubmit modal, row Play queue-position badges, parallel résumé queue running up to 3 jobs concurrently, detaching-kernel résumé queue take-status reporting, full **Submit with Orbit** assisted-application execution, compact header, instant cached stage tabs, unified collapsible **Running jobs** bar and per-job résumé queue cancellation via `POST /regenerate/cancel-job`, details-needed posting-page reader schedule `career-posting-reads`, nightly closed-posting archival and job-page questions/resubmit panel, direct-opportunity intake and full recruiter contacts, deleted-job restoration via `career_restore_job` and history view, unified non-blocking server-side résumé generation queue, detached concurrent résumé and cover-letter runs with three-way `POST /runs/commit` merge, bounded concierge facts read
against large-store timeouts, assisted-run and mail-check reliability, active engine run
surfacing with Cancel run, Application tracking ledger, Failed applications CAPTCHA
triage and lifecycle/failed CSV and JSON exports), **Video Studio 1.14.24**
(in-place title/caption text styling, full `.srt` SubRip caption import/export, 29-header pre-read guards, redacted exports and
project catalog summary with JSON/Markdown brief exports),
**Motion Studio 0.5.0** (11-table `native: relational` `pkg_motion_studio` metadata schema and projection across revisions, assets, render jobs and transfers while keeping binary payloads on disk, six dedicated EffectCraft on-screen control areas,
composition catalog summary, quick sort chips, `Escape`/Clear reset and CSV/JSON/Markdown brief exports), **Portrait Studio 1.18.3**
(gallery search/mode/status/sort filters, clickable chips, 19-header pre-read guards, per-mode `GET`/`HEAD` summary
and redacted CSV/JSON/Markdown exports), **Scene Studio 0.5.3** (self-contained glTF 2.0 / GLB 3-D PBR viewer,
portfolio catalog summary, pure-DOM kind chips, 29-header pre-read guards, bounded SQL reads, redacted exports, Clear/`Escape` triage and native CSV/JSON/Markdown brief
exports), **Camera Ops 1.3.3** (30-header pre-read guards, PEM/credential scrubbing, Captures filter chips and export toolbar, Fleet Health summary
strip, searchable Command history and native CSV/JSON/Markdown exports), **Audio Studio
1.4.0** (6-table `native: relational` `pkg_audio` schema and `pool.relational` primary-read/dual-write repository wiring while keeping raw WAV/MP3 media in `BlobStore` on disk, Rendered masters vault, studio mastering summary, explicit SQL `LIMIT` caps, zero-`innerHTML` tracks, saved-session filter and
authorized native mix-sheet/mixdowns/catalog CSV/JSON/Markdown exports), **Cloud 1.3.6** (billing
accounts overview, clickable billing-status triage chips, `Escape` reset and `GET`/`HEAD` GCP projects summary/CSV/JSON/Markdown
exports), **Storage 1.4.10** (DOM-only local files inspector card with quota bar, category filters, Clear/`Escape` resets and
local/notes CSV/JSON/Markdown exports), **System 1.0.4** (System Hub launcher with
infrastructure filters and summary across Identity Hub, Storage and Cloud), **Home
Workspace (`workspace`) 1.0.4** (Switchboard Calendar in My Day, Career stories setup
step and pure-DOM readiness chips), **Daily Trade Recap 1.3.15** (30-header pre-read `403` guards, PEM/credential scrubbing, RFC-9110 `405`, owner-scoped recap
journal summary, pure-DOM status chips and CSV/JSON/Markdown brief exports), **Vids
Studio 1.6.17** (pure-DOM Saved jobs summary, status chips, Clear/`Escape` triage, 29-header pre-read guards, redacted exports, deterministic sorting and CSV/JSON/Markdown brief export toolbar), **Calling Assistant
0.1.20** (Call reports summary, status chips, 19-header pre-read guards, bounded SQL reads, Clear/`Escape` triage and redacted CSV/JSON/Markdown exports), **Payments
1.1.11** (Recent payments ledger summary, clickable mode pills, full-toolbar `Escape`/Clear triage and redacted CSV/JSON/Markdown
exports), **Sat Ops 1.3.5** (42-header pre-read guards, SGP4 pass schedule CSV/`.ics` and orbit catalog
`GET`/`HEAD` summary/CSV/JSON/Markdown exports), **Ocean Lab 1.4.6** (29-header pre-read guards, bounded SQL `LIMIT` caps, Harvest Console, Blade Studio BEMT,
measured-mass displacement check, Explorer medium chips and vehicle/run portfolio CSV/JSON/Markdown exports), **Aero Lab 1.4.15** (real-chain certification and physical build-evidence gate, 29-header pre-read guards, bounded SQL reads, `home-summary` hardening, owner-scoped vehicle portfolio and parts/BOM summaries, pure-DOM parts triage chips and formula-safe CSV/JSON/Markdown exports), **Scan to
Print 0.10.25** (CAD-07 confidence, CAD-08 print prep, 29-header pre-read guards, bounded SQL reads, `GET`/`HEAD` scan summary and
sorted CSV/JSON/Markdown job exports), **Shopping (`purchasing`) 1.6.6** (price watches, monthly budget vs. tracked handoffs,
price-watch summary, full-toolbar `Escape` triage and List/Handoffs/Price-watch CSV, JSON and Markdown brief exports),
**Embodied Swarm 0.20.25** (`GET`/`HEAD` task summary, 35-header pre-read guards, bounded SQL reads, `home-summary` hardening, deterministic sorting and
CSV/JSON/Markdown exports), **Social 1.8.0** (`ENABLE` and `FORCE ROW LEVEL SECURITY` across all legacy social tables, `ON DELETE SET NULL` draft-reference cleanup, normalized `native: relational` `pkg_social` schema, 18-header pre-read guards, explicit SQL `LIMIT` caps, multi-platform scheduling queue, pure-DOM Engage Signals and saved-drafts summaries, network chips, Clear/`Escape` triage and
CSV/JSON/Markdown brief exports), **Travel 1.3.15** (fare-watch budget summary,
watch and recent-search trip-type chips, Clear/`Escape` triage, 29-header pre-read guards, bounded SQL reads, `.ics`/CSV/JSON/Markdown watch exports and recent trip search
summary/CSV/JSON/Markdown exports), **Eats 1.5.15** (hand-off history filtering, repeat-spot
summary, clickable time-window and top-spot chips, Clear/`Escape` triage, 26-header pre-read guards, Settings remembered-notes category chips/exports and CSV/JSON/Markdown brief exports), **Movies &
TV 1.1.17** (watchlist status toggles, summary/filter/sort, bounded SQL reads, 29-header pre-read guards, CSV/JSON/Markdown exports and
monotonic taste-preference hydration guard), **Kid Lens (`youtube-kids`) 1.4.8**
(per-child top-channel explorer, summary strip, min-watch chips, 34-header pre-read guards, bounded SQL reads and
child-privacy-hardened CSV/JSON/Markdown exports), **Animatronics 0.2.22** (shared
servo catalog, 35-header pre-read guards, bounded SQL reads, `home-summary` hardening, `GET`/`HEAD` workshop summary and sorted rig/run CSV/JSON/Markdown exports), **Engineering shelf
1.0.4** (38-header pre-read guards, fail-closed shelf authorization and caller-override/identity bounds hardening), **Design Studio 0.4.25**
(project progress summary, Products filter toolbar and CSV/JSON/Markdown exports),
**Brand Graphics 1.4.11** (kinetic storyboard motion, render summary and CSV/JSON/Markdown
exports), **Little Monsters 1.11.0** (`ENABLE` and `FORCE ROW LEVEL SECURITY` and natural anti-duplication unique indexes across all 36 `lm_*` tables, 39-table `native: relational` `pkg_little_monsters` schema with 71 composite foreign keys and `<= 64 KiB` classroom RAG chunks, My Day assignment summary, filter toolbar, 29-header pre-read guards, bounded `LIMIT 500` assignment reads and
CSV/JSON/Markdown exports), **Marketing Engine 0.6.20** (campaign portfolio summary, Stage filter, 18-header pre-read guards, bounded SQL reads and Scorecard/ROI
CSV/JSON/Markdown exports), **Intelligent Trades 1.64.0** (Forced RLS across all legacy trading tables, 25-table normalized `native: relational` `pkg_intelligent_trades` schema and `pool.relational` adapter, AI Quant Desk plus owner-scoped
watchlist summary, bounded 500-row reads, pre-read override guards, Clear/`Escape` triage and formula-safe CSV/JSON/Markdown exports), **Finance 1.10.0** & **Finance experience 1.1.2** (Forced RLS across all 23 legacy finance tables, normalized `native: relational` `pkg_finance` schema and `pool.relational` adapter, Plaid link, Update
Mode, reconciliation, 29-header pre-read guards, bounded SQL reads, recurring summary and cancel-savings CSV/JSON/Markdown exports, goals summary/CSV/JSON/Markdown exports and
fail-closed experience readiness root), **Publishing Studio 0.5.23** (inline rich text editing, page/object-scoped
edits, 29-header pre-read guards, bounded SQL reads, creative-suite desktop skin and `GET`/`HEAD` catalog summary/CSV/JSON/Markdown exports), **Creative Studio 1.5.9** (pre-render scene
review, voice/captions/music/language controls, 35-header pre-read guards, bounded SQL reads, Video Studio project handoff and
source-projects summary with CSV/JSON/Markdown storyboard exports),
**Phone & Device Control 1.22.0** (10-table `native: relational` `pkg_phone_control` metadata schema and dual-write projection keeping binary screenshots, recordings and transfers on disk, `GET`/`HEAD` fleet summary chips, device status
filter, 29-header pre-read guards, bounded SQL reads, `home-summary` hardening and owner-scoped CSV/JSON/Markdown exports), **World Intelligence 1.5.3** (By source search/rating filters, Entity graph
co-mention filters, tracked subjects summary, pure-DOM `Escape`/Clear resets and sentiment/neighbors/subjects CSV,
JSON and Markdown brief exports), **Games 1.1.7**
(Games Hub launcher with summary chips, filter deep-links, live Markdown brief preview, Copy catalog CSV and catalog JSON/CSV/Markdown helpers), **LoRA Studio 1.10.20** (compact desktop skin, model
version summary, clickable status chips, Clear/`Escape` triage, 29-header pre-read guards, bounded SQL reads and redacted CSV/JSON/Markdown exports), **Dungeon
Master (`dnd`) 0.23.2** (pure-DOM My Characters class chips, search, 18-header guards, bounded SQL caps and roster summary/CSV/JSON/Markdown exports), **Game
Show 0.14.3** (Hall of Fame show chips, Clear/`Escape` triage, 29-header pre-read guards, bounded SQL reads, `home-summary` hardening, per-show summary and standings CSV/JSON/Markdown
exports), **Drone Ops (`drone`) 1.4.10** (42-header pre-read guards, PEM scrubbing, corridor/formation draft handoffs, `GET`/`HEAD`
mission analytics and CSV/JSON/Markdown exports), **Print Ingest 0.6.0** (`ENABLE` and `FORCE ROW LEVEL SECURITY` and natural unique indexes on `print_intake` and `print_intake_rule`, 7-table `native: relational` `pkg_print_ingest` schema decomposing `native_rag_collections` mega-rows into `<= 32 KiB` chunk rows, 30-header pre-read guards, PEM scrubbing, Print Inbox summary,
source chips and CSV/JSON audit exports), **Career Coaching 0.2.2** (coach/seeker
clickable chips, 35-header pre-read guards, bounded SQL reads, `GET`/`HEAD` summaries and formula-safe CSV/JSON/Markdown exports), **Job Apply 1.3.2** (47-header pre-read guards, readiness badges,
missing-device recovery, `diagnostics.json` and pure-DOM zero-table Apply run-ledger
summary with CSV/JSON/Markdown exports), **Futures Research
1.2.4** (30-header pre-read guards, `GET`/`HEAD` overview filters, interactive status triage chips and CSV/JSON/Markdown audit exports), **Kalshi 1.11.0**
(Forced RLS across all legacy Kalshi tables, normalized `native: relational` `pkg_kalshi` schema and `pool.relational` adapter, 30-header pre-read guards, `GET`/`HEAD` category and alert summaries, triage chips, explicit bounded SQL `LIMIT` caps and markets/alerts CSV/JSON/Markdown exports), **Spaces 0.12.0**
(5-table `native: relational` `pkg_spaces` metadata schema and primary-read/dual-write adapter keeping `.ply`/`.splat` geometry on disk, scan library chips, 35-header pre-read guards, bounded scan exports, `GET`/`HEAD` summary and CSV/JSON/Markdown exports), **Venture Plan 1.6.3** (Assumption
Ledger triage filters, 30-header pre-read guards, bounded SQL reads, `home-summary` hardening, `GET`/`HEAD` summary and sorted CSV/JSON/Markdown exports), **Pumpkin 1.4.10** (35-header pre-read guards, `MAX_CUSTOM_PRESETS` SQL cap, `GET`/`HEAD` saved-lines summary,
filter and CSV/JSON/Markdown exports), **AI Bake-Off 1.1.13** (portfolio metrics summary, lane
chips, 19-header pre-read guards, bounded SQL reads and report CSV/JSON/Markdown exports), **Developer Workspace Index 0.2.11** (operator
catalog chips, 29-header pre-read guards, RFC-9110 `405`, Clear/`Escape` reset, `GET`/`HEAD` summary and CSV/JSON/Markdown exports), **Identity Hub 1.2.16** (account chips,
32-header pre-read guards, bounded SQL reads, `GET`/`HEAD` inventory summary and redacted CSV/JSON/Markdown exports), **Person Model 1.3.0**
(6-table `native: relational` `pkg_person_model` schema with `fact_norm` and `name_norm` anti-duplication unique constraints and primary-read/dual-write adapter, 36-header pre-read guards, business-card chips, `GET`/`HEAD` summary and redacted CSV/JSON/Markdown exports),
**Switchboard 0.7.13** (`GET`/`HEAD` Streams pipeline summary, 29-header pre-read guards, bounded SQL reads, chips and posts CSV/JSON/Markdown exports),
**Intelligent Communication (`email-summarizer`) 1.10.0** (Forced RLS across all legacy mail, digest, watch and social tables, normalized `native: relational` `pkg_email_summarizer` schema and `pool.relational` adapter, Inbox Mailbox Watches with 31-header pre-read guards, bounded SQL reads and `hits.{csv,json,md}` exports plus
`GET`/`HEAD` Social desk summary with chips and CSV/JSON/Markdown exports), **Sports Edge 0.12.13** (`GET`/`HEAD` watchlist/slate
summaries, 25-header pre-read guards, bounded SQL reads, clickable triage chips, Brier calibration and CSV/JSON/Markdown exports), **Fantasy Football 0.5.4**
(bye-week outlook, realised win rate grading, 19-header pre-read guards, bounded SQL reads, week ledger filters and `GET`/`HEAD` CSV/JSON/Markdown exports), **Capability
Ideation 1.0.5** (35-header pre-read guards, owner-scoped discovery summary, status chips and CSV/JSON/Markdown exports),
**Capability Ideator 1.1.15** (35-header pre-read guards, operator/`@app-admin` status chips and CSV/JSON/Markdown
exports), **Circuit Lab 0.9.17** (bought-parts catalog, 30-header pre-read guards, bounded SQL reads, `home-summary` hardening, `GET`/`HEAD` design summary and
design/parts CSV/JSON/Markdown exports), **CAD Studio 0.5.26** (CAD-10 structural
screening/release, 29-header pre-read guards, bounded SQL reads, `GET`/`HEAD` model summary and sorted model/feature CSV/JSON/Markdown exports), **Drone Relay
0.5.13** (29-header pre-read guards, SQL `LIMIT 500`, LinkTransport, ESP-NOW serial adapter, relay-plan summary, feasibility chips and CSV/JSON/Markdown brief
exports), **Intelligent Operations 1.10.0** (`ENABLE` and `FORCE ROW LEVEL SECURITY` and natural anti-duplication unique indexes across all 34 `operations_*` tables, 35-table `native: relational` `pkg_intelligent_operations` schema and `pool.relational` adapter, 30-header pre-read guards, bounded SQL caps, investigations summary and RCA CSV/JSON/Markdown
exports), **Intelligent Processing 1.1.6** (30-header pre-read guards, filtered queue summary and CSV/JSON/Markdown
exports), **Hello Open Swarm (`hello-oshal`) 1.2.12** (36-header pre-read guards, `status.{json,csv,md}` attachment
downloads and DOM-only diagnostics), **Intelligent Career group
(`intelligent-career`) 1.1.18** (Interviews tile, ADR-141 zero-code/authz cap/forced-RLS/Test Lab parity guards),
**Intelligent Sports 1.0.8** (ADR-141 zero-code/authz cap/forced-RLS/Test Lab parity guards and Chromium ribbon E2E), **Marketing
Suite 1.1.8** (explicit default view, ADR-141 member contract invariants and Chromium browser hardening E2E), **Home (`home-experience`) 1.0.10**, **Business experience
1.0.9**, **Classroom experience 1.0.10**, **Commons (`commons-experience`) 1.1.11**,
**Jarvis (`jarvis-experience`) 1.1.10**, **Orbit (`orbit-experience`) 1.1.11** &
**Studio (`studio-experience`) 1.1.10** (fail-closed experience authorization and
`GET`/`HEAD /` readiness roots, `nosniff`, `private, no-store`, RFC-9110 `405` parity, `<= 256` member binding
closure, skip-link accessibility and `>= 44px` phone controls),
**Bot Forge (`codex-packer`) 1.3.5** (35-header pre-read guards, RFC-9110 `405`/`HEAD` parity, pure-DOM workspace, approval chips and Starter
Blueprints CSV/JSON/Markdown exports), **Program Instructions
0.1.12** (service-only distilled bridge/facts `GET`/`HEAD` catalog summary, 31-header pre-read guards, bounded limits and hardened CSV/JSON/Markdown exports),
the five December 19 packages now published in the 94-package `oswarm-apps` `10e51287` snapshot
(**Business Advocate 1.1.3** with portfolio summary, 19-header pre-read guards, bounded SQL reads and charter/workspace CSV/JSON/Markdown
exports, **Business Ledger 1.5.0** with entity/account/reversal foreign-key constraints, normalized `native: relational` `pkg_business_ledger` schema, Schedule C, Form 1099-NEC, 29-header pre-read guards, bounded SQL reads, `home-summary` hardening and AR aging
CSV/JSON/Markdown exports and overdue chips, **Service Ops 1.0.3** with 1099 Contractors tab, 25-header pre-read guards, bounded SQL reads and redacted
CSV/JSON/Markdown exports, **Service Ops Public Links 1.0.3** with strict token-route privacy, RFC-9110 `405`, CSP hardening and `GET`/`HEAD` HTML/JSON/CSV/Markdown downloads, and **Local Growth Engine 1.0.3** with traction summary, 19-header pre-read guards, bounded SQL reads, channel chips and
CSV/JSON/Markdown exports), and kernel **Stream
Master** ambient transcripts and review in Jarvis. Shipments merged after `b34023f56`
track ahead of the `10e51287` `oswarm-apps` catalog cutover; the pinned per-package
pages under [Application product pages](applications/catalog/README.md) stay
anchored to their reviewed snapshot until the next per-page snapshot re-pin. Read the manifest at the selected commit when identifying a package. A
README or product overview may describe features newer than the installer-selected
version.

Ordinary installer reruns retain an existing staged catalog and password. Use
App Loader's update workflow to review package changes. This page changes no
image, catalog or companion selection and does not ask installations to upgrade.

## Readiness and verification are separate

Publishing a snapshot, installing a package, connecting a provider and completing
a workflow establish different things. Public package audits may be pending;
inspect the record for the package and version in question. For example, the
December 17 snapshot's [Scene Studio audit](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/scene-studio.json)
is pending. A catalog description is not a passed workflow result.

The [installation guide](installation.md#one-command) records qualification for
installer paths. The [Orbit guide](orbit.md#verification-scope) records the scope
of its named release's checks. Preserve those scopes when evaluating newer
features or a different operating system.

## How to document a verified release combination

A release description that claims a tested combination should identify:

- The server version and immutable image digest.
- The exact public catalog commit and application versions exercised.
- Orbit and browser/add-on versions used when computer control is involved.
- Operating systems and architectures actually tested.
- Completed user workflows, evidence and known limitations.
- Upgrade, retained-data and rollback procedures for that combination.

The [November 30 validation](release-validation-2026-11-30.md) applies these
requirements to the existing default image/catalog and the published Orbit npm
module. Its scope is explicit: installer lifecycle, real native example and
basic companion protocol. Keep moving snapshots and complete application
workflow qualification distinguishable from that result.

Read [the product guide](product.md) to understand the workspace,
[getting started](getting-started.md) for installation and
[support](support.md) to report the exact combination that failed.

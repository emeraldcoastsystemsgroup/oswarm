# Repositories, published components and compatibility

oswarm has separate server, application and computer-companion releases. This
page identifies their roles, the published installer defaults observed on
**November 30, 2026**, and newer published companion and shipped application
milestones as of **December 19, 2026**. Read the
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
| Public catalog main | [December 17 snapshot `81d5b589`](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/81d5b5896c90672eed5f342012d2d3393308aab3) (preceded by [`38f5f025`](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e), which the catalog guide pins) | Newer source snapshots on `oswarm-apps` `main`. They do not replace the installer's selected catalog. |
| Public Orbit download (Windows x64) | [Orbit 0.9.4](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.9.4) | Current Windows x64 companion release (NSIS installer, portable ZIP, `SHA256SUMS.txt`) adding the Windows Blender add-on bridge and shell-line cursor/marks visibility fix. |
| Public Orbit download (Linux / npm) | [Orbit 0.7.40](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.7.40) | Linux companion packages and npm archive published November 17. This does not certify it with every server/catalog combination. |

For example, the installer's catalog contains Scene Studio **0.4.4**;
the December 17 snapshot contains **0.4.13**. Shipped application versions on
active servers also move ahead of the public catalog snapshot between snapshot
cuts—including **Create 1.20.36** (`29/29 = 100%` Create tool parity: Spot Heal/Clone
Stamp retouching, Skew/Perspective/Warp transforms, one-action background removal,
selections as a tool, PDF 1.4/PSD/WebP exports, custom fonts, touch pinch-zoom/pan,
approval-held generative region editing and canvas expansion, curated CC0 1.0 stock
images with attribution, and consent-gated visual readability inspection),
**Payroll 2.4.27** (`51/51` all 50 US states + DC withholding and quarterly returns,
35 local/SDI/PFML rules, statutory garnishment waterfall preview, isolated read-only
Employee Self-Service, and Annual Employer Tax Reconciliation with Form 941/W-3 CAWR
tie-out, Form 940 FUTA + Schedule A and native CSV export), **AI Office
(`presentations`) 2.20.26** (full-screen Slide Presenter Mode with speaker notes,
next-slide preview, timer and `office-present-deck` tool), **PDF Workbench 0.4.10**
(drag-and-drop and touch Page Organization, CCW/CW 90° rotation and positional
source-page insertion), **Calendar Preparation 1.7.0** (RFC 5545 `.ics` and
formula-safe `.csv` exports, conflict detection and free/busy open-slot finder),
**Smart Home 1.9.7** (category/room filters and inventory CSV/diagnostics JSON
exports), **Feeds 1.3.0** (interactive channel/mood/keyword triage and CSV/JSON
exports), **Life 1.1.0** (Life Desk Overview launcher and CSV directory export),
**Spotify 1.2.0** (live playlist filter, taste profile editor and CSV/JSON exports),
**Get a Ride (`rides`) 1.6.0** (Trips history search/filter, fare-estimate summary
and CSV/JSON exports), **Intelligent Career (`career-hunter`) 1.91.1**
(assisted-run and mail-check reliability, pre-refusal zero-write guards, legacy
Mobile retirement, complete `kernelWriteRule` audit, bounded zero-PII
unknown-page `seen` context and `CareerPendingWrites` mid-retry coalescing
protection), **Video Studio 1.14.21** (in-place title/caption text styling
with font, color and background box in live preview and FFmpeg export), **Motion
Studio 0.4.23** (six dedicated EffectCraft on-screen control areas for blend mode,
track matte, text animation presets, markers, layer styles and null layers),
**Portrait Studio 1.18.0** (gallery search/mode/status filters and native CSV/JSON
exports), **Scene Studio 0.5.0** (self-contained glTF 2.0 / GLB 3-D PBR viewer,
project/script/revision filters and native CSV/JSON revision exports), **Camera
Ops 1.3.0** (Captures filter/export toolbar, Command history viewer and native
CSV/JSON exports), **Audio Studio 1.3.0** (Rendered masters vault, saved-session
filter and authorized native mix-sheet/mixdowns/report exports), **Cloud 1.3.3**
(billing accounts overview, billing/keyword filters and GCP projects CSV export),
**Storage 1.4.7** (DOM-only local files inspector card with quota bar and CSV
export), **Home Workspace (`workspace`) 1.0.3** (Switchboard Calendar in My Day
and Career stories setup step), **Vids Studio 1.6.14** (Saved jobs summary and
CSV export toolbar), **Calling Assistant 0.1.17** (Call reports summary and CSV
export toolbar), **Payments 1.1.8** (Recent payments ledger summary, filters and
CSV export), **Sat Ops 1.3.2** (SGP4 pass schedule CSV/`.ics` and orbit
catalog summary/CSV exports), **Ocean Lab 1.4.3** (Harvest Console, Blade
Studio BEMT, measured-mass displacement check and vehicle/run portfolio CSV
exports), **Scan to Print 0.10.22** (CAD-07 confidence, CAD-08 print prep, scan
summary and CSV/JSON job exports), **Shopping (`purchasing`) 1.6.1** (price
watches and mobile layout), **Embodied Swarm 0.20.22** (task summary, filters
and CSV/JSON exports), **Social 1.7.8** (multi-platform scheduling queue),
**Animatronics 0.2.19** (shared servo catalog, workshop summary and rig/run
CSV/JSON exports), **Engineering shelf 1.0.2** (fail-closed shelf authorization
hardening), **Design Studio 0.4.18**, **Intelligent Trades 1.63.0** (AI Quant
Desk), **Finance 1.9.0** & **Finance experience 1.1.0** (Plaid link, Update Mode
and reconciliation), **Publishing Studio 0.5.20** (inline rich text editing and
creative-suite desktop skin), **Creative Studio 1.5.6** (pre-render scene review
and voice/captions/music/language controls), **Phone & Device Control 1.21.0**
(device status filter and owner-scoped CSV/JSON exports), **World Intelligence
1.5.0** (By source search/rating filters and sentiment CSV/JSON exports),
**Games 1.1.4** (Games Hub launcher surface), **LoRA Studio 1.10.17** (compact
desktop skin, model version summary and CSV export), **Dungeon Master (`dnd`)
0.23.0** (My Characters filter and roster CSV/JSON exports), **Game Show
0.14.0** (Hall of Fame filter and standings CSV/JSON exports), **Drone Ops
(`drone`) 1.4.7** (corridor/formation draft handoffs, mission analytics and CSV
export), **Print Ingest 0.5.6** (Print Inbox summary, search/source filter and
CSV audit export), **Career Coaching 0.2.0** (coach triage/seeker share filters
and read-only CSV exports), **Job Apply 1.3.0** (readiness badges, missing-device
recovery banner and `diagnostics.json` export), **Futures Research 1.2.1**
(overview filters and native CSV/JSON audit exports), **Kalshi 1.10.8**
(category edge breakdown and markets/alerts CSV/JSON exports), **Spaces
0.11.0** (scan library filters and CSV/JSON exports), **Venture Plan 1.6.0**
(Assumption Ledger triage filters and CSV/JSON exports), **Pumpkin 1.4.7**
(saved-lines summary, filter and CSV export), **AI Bake-Off 1.1.11** (portfolio
metrics summary, job filters and report CSV/JSON exports), **Developer
Workspace Index 0.2.9** (operator catalog filter and CSV/JSON exports),
**Identity Hub 1.2.13** (account filters and redacted connection inventory
CSV/JSON exports), **Person Model 1.2.10** (business-card relationship filters
and redacted profile-card CSV/JSON exports), **Switchboard 0.7.10** (Streams
pipeline summary and posts CSV/JSON exports), **Intelligent Communication
(`email-summarizer`) 1.9.1** (Inbox Mailbox Watches and Social desk summary
with CSV/JSON exports), **Sports Edge 0.12.10** (watchlist/slate filters, Brier
calibration and CSV/JSON ledger exports), **Fantasy Football 0.5.1** (realised
win rate grading, week ledger filters and CSV/JSON exports), **Capability
Ideation 1.0.3** (owner-scoped discovery summary, filters and CSV/JSON
exports), **Capability Ideator 1.1.13** (operator/`@app-admin` status filters
and CSV/JSON exports), **Circuit Lab 0.9.14** (bought-parts catalog, design
summary and design/parts CSV exports), **CAD Studio 0.5.23** (CAD-10 structural
screening/release, model summary and model/feature CSV exports), **Drone Relay
0.5.10** (LinkTransport, ESP-NOW serial adapter, relay-plan summary and CSV/JSON
exports), **Intelligent Operations 1.9.25** (investigations summary and RCA
CSV/JSON exports), **Intelligent Processing 1.1.4** (filtered queue summary and
CSV/JSON exports), **Hello Open Swarm (`hello-oshal`) 1.2.10** (`status.json`
attachment download and DOM-only diagnostics), **Intelligent Career group
(`intelligent-career`) 1.1.16** (Interviews tile and 95/95 Test Lab parity),
**Intelligent Sports 1.0.6** (toolbar contract and Chromium ribbon E2E),
**Marketing Suite 1.1.6** (explicit default view and Chromium ribbon E2E),
**Business experience 1.0.7** & **Classroom experience 1.0.8** (fail-closed
experience authorization, `nosniff`, featured-bundle alignment and `>= 44px`
phone controls), **Bot Forge (`codex-packer`) 1.3.3** (pure-DOM workspace,
Starter Blueprints filter/load/CSV/JSON exports and authored-bot filters),
**Program Instructions 0.1.10** (service-only distilled bridge/facts catalog
summary and CSV/JSON exports), five newly admitted packages queued for the next
`oswarm-apps` snapshot cut (**Business Advocate 1.1.1** with portfolio summary
and charter/workspace CSV/JSON exports, **Business Ledger 1.2.0** — advancing
through `1.4.0` with Schedule C and Form 1099-NEC, **Service Ops 1.0.1** with
1099 Contractors tab and redacted CSV/JSON exports, **Service Ops Public Links
1.0.0**, and **Local Growth Engine 1.0.1** with traction summary and CSV/JSON
exports), and kernel **Stream
Master** ambient transcripts and review in Jarvis. These server shipments are
tracked ahead of the next `oswarm-apps` catalog cutover; the pinned per-package
pages under [Application product pages](applications/catalog/README.md) stay
anchored to their reviewed snapshot until the next public catalog snapshot
publishes. Read the manifest at the selected commit when identifying a package. A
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

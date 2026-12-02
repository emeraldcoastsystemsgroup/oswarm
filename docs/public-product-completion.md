# Public product documentation completion ledger

This ledger tracks the full product/distribution documentation review requested
November 30, 2026. The work preserves private source, existing repository visibility,
licences, existing installer selections and application services.

| Stage | Delivered result | Evidence |
| --- | --- | --- |
| 1. Product narrative and repository strategy | Product-first distribution README, practical product guide, repository roles and a recorded distribution decision. Public package exports remain separate from private development history. | [Product](product.md), [strategy review](public-product-strategy.md), [repository/compatibility guide](releases-and-compatibility.md); oswarm PRs [#2](https://github.com/emeraldcoastsystemsgroup/oswarm/pull/2) and [#3](https://github.com/emeraldcoastsystemsgroup/oswarm/pull/3). |
| 2. Installation, first use and operation | Connected guides for first run, providers, application selection/access, day-two operations, troubleshooting, FAQ and support; download/checksum guidance. | [Documentation index](README.md), [getting started](getting-started.md), [release downloads](https://github.com/emeraldcoastsystemsgroup/oswarm-releases), releases [PR #1](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/pull/1). |
| 3. Legacy entry points | Prominent current-distribution notice before the legacy README's old installation instructions; repository descriptions/homepages distinguish product, native staging, historical catalog, downloads and legacy source. | Legacy [PR #1141](https://github.com/emeraldcoastsystemsgroup/oshal/pull/1141), merge `5f02694e`; historical catalog [PR #1](https://github.com/emeraldcoastsystemsgroup/oshal-apps/pull/1), merge `2efe8506`. Existing packages, history and licences preserved. |
| 4. Release alignment and actual readiness results | Exact image/catalog/companion identities, default-versus-newer application version matrix, isolated installer lifecycle and native example tests, and real protocol checks using the published Orbit artifact. Existing defaults retained. | [Validation report](release-validation-2026-11-30.md) and its nonsecret receipts; reproducible [installer test](../scripts/test-install.sh), [native test](../scripts/test-native-package-release.py) and [Orbit protocol test](../scripts/test-orbit-release.cjs). |
| 5. Native application authoring | Current package contract, factories, access/data/network boundaries, accurate source capture, read-only development mount, confirmation/preview/install/reload workflow and public example tests. Historical core-CLI material is explicitly labelled. | [Public authoring walkthrough](applications/authoring.md) and acceptance script. The [full native guide](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/main/NATIVE-APPLICATIONS.md) is available in the published catalog. |
| 6. Application-level product coverage | Individual pages for all 90 packages in reviewed public snapshot `850810a6`: purpose, tailored first workflow, requirements/resources, roles, data/lifecycle, exact version boundary and evidence scope. Groups, experience shells and background services are distinguished. | [Application index and version matrix](applications/catalog/README.md); maintained source copy `PRODUCT-GUIDE.md` travels with the staged native export. |
| 7. Publication, source preservation and maintenance | Maintained source documentation and the host publisher merged through the required source gate. The separate native catalog was initially validated in private mode. The owner made it public on December 1, 2026, and its hourly host job runs with Actions disabled. Remote history/content checks and an unchanged-source rerun passed. The legacy publishing timer is retired. | Private maintained-source PR #1213, merge `659ff4a8`; [Git/channel strategy](git-and-catalog-strategy.md) and [publication receipt](validation/2026-11-30-native-catalog.json). [Public native catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps). |

## Architecture and visual documentation refresh

The initial delivery did not provide a complete current-kernel manual or visual
process library. The follow-up review adds [the architecture manual](architecture/README.md),
[execution](architecture/execution.md), [authority/data](architecture/security-and-data.md),
[application boundaries](architecture/application-contract.md), [operating model](architecture/operating-model.md)
and [linked process flows](processes/README.md). [The gallery](../diagrams/README.md)
contains GitHub-readable vector images, editable Mermaid sources and offline
interactive viewers. Public [`oshal/docs/kernel`](https://github.com/emeraldcoastsystemsgroup/oshal/tree/main/docs/kernel)
carries the reviewed manual and graphics itself, with historical source material
clearly separated at the repository and topic entry points.

The feature map now uses linked product capabilities instead of stale manually
maintained component totals. The conversation contract is reconciled with
maintained native named ownership and background-intent behavior. These describe
current contracts; existing image/catalog/Orbit release acceptance remains scoped
to its named artifacts. The [documentation standard](maintaining-documentation.md)
and local checker define related-document and visual/mirror maintenance.

## Product validation scope

The installer lifecycle passed on Linux x64. The native acceptance run passed
14 checks including fixture cleanup. The unmodified compiled module from the
checksum-verified public Orbit 0.7.40 npm archive passed four real protocol
checks with control disabled. The documented public example's two source-test
files passed 12 tests with no skips. Product-page completeness and pinned/local
links were checked separately.

These results establish their named boundaries. They do not certify every
application, provider or engine workflow, every OS installer, browser add-on
installation or desktop Blender control. Application pages label that distinction
explicitly. Live-service usability work has its own versioned evidence.

The maintained-source branch `e1b10610` completed its 164-check full plan through
the supported same-tree retries. All 149 required checks are covered; 14 existing
retired-runtime exclusions and one live-engine exclusion remain untested. Publication regressions include
deleted-credential history detection, private-data/asset boundaries, destination
identity and visibility, source-history refusal and preservation of success state.
The publication receipt records the full run and retry counts separately.

## Source and publication receipts

The [Git and catalog strategy](git-and-catalog-strategy.md) makes the private
source/public export/release boundary explicit, including how public fixes are
reconciled into source so the next snapshot preserves them.

The earlier unpushed documentation copy was reconciled into the maintained
application source; the public catalog receives a sanitized snapshot rather
than that private development history. Its source `README.md`,
`GETTING-STARTED.md`, `BUILDING-EXTENSIONS.md`, `NATIVE-APPLICATIONS.md` and
`PRODUCT-GUIDE.md` preserve the documentation. Existing technical package notes,
generated catalog sections and engine reference anchors remain available.

The first private native snapshot was an independent root commit. Subsequent
merged application changes produced their own clean catalog snapshots; their
history contains no private development commits. The November 30 staging
checkpoint was downloaded from GitHub and checked for complete-history secrets,
excluded internal files, native package URLs and onboarding links. Repeating the
job with unchanged source kept the same catalog commit. The private visibility
fence and disabled Actions were verified; the job never changes repository visibility.

The release decision does not change the installer image or catalog pin, deploy
a server, rewrite the website, change a repository's visibility or change any
licence. The website's older run-local instructions are identified in the strategy
review; the current repository installation guide is the documented route.

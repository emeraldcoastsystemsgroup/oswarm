# Repositories, published components and compatibility

oswarm has separate server, application and computer-companion releases. This
page identifies their roles and the published references observed on
**November 30, 2026**. Read the [actual release validation](release-validation-2026-11-30.md)
for the isolated installer, native-example and published Orbit protocol results.
The linked installer locks and release notes remain the authorities for the
version you install.

## Which repository to use

| Repository | Purpose | Start here when you want to |
| --- | --- | --- |
| [oswarm](https://github.com/emeraldcoastsystemsgroup/oswarm) | Current public distribution: installers, templates and documentation. | Understand the product, install a server or operate it. |
| [oshal-apps](https://github.com/emeraldcoastsystemsgroup/oshal-apps) | Public application packages exported from maintained application source. | Browse applications or inspect package code and manifests. |
| `oswarm-apps` | Separate native catalog, staged privately for owner review; publication runs as a host job with Actions disabled. | Use the native channel after the owner publishes it. Existing installer pins remain unchanged. |
| [oswarm-releases](https://github.com/emeraldcoastsystemsgroup/oswarm-releases) | Release downloads and checksum files. | Download the specific companion release and platform asset you need. |
| [oshal](https://github.com/emeraldcoastsystemsgroup/oshal) | Current [native kernel documentation](https://github.com/emeraldcoastsystemsgroup/oshal/tree/main/docs/kernel), plus the preserved legacy source and its licence. | Understand the native kernel without its source, or refer to the explicitly historical distribution. New installations use `oswarm`. |

The current kernel source and application development source are maintained
privately. Public application publication exports selected source into its own
repository history; it does not publish the private kernel or development
history. A recent catalog snapshot can still contain historical documentation.

The new native channel starts with sanitized snapshot history and stays private
until its owner publishes it. Historical `oshal-apps` history is preserved. The
publisher never copies development history, changes visibility or promotes the
public installer pins automatically.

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
| Default catalog | `3a0e0764f143472ac3f181bd0f98127cc23dd90b`, a November 6 snapshot | The catalog selected by [install.sh](../install/install.sh) and [install.ps1](../install/install.ps1). |
| Public catalog main | [November 30 snapshot `850810a6`](https://github.com/emeraldcoastsystemsgroup/oshal-apps/commit/850810a6ea346e57fad8e6b53be8de9c164b53fe) | A newer source snapshot. It does not replace the installer's selected catalog. |
| Public Orbit download | [Orbit 0.7.40](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.7.40) | A companion release published November 17. This does not certify it with every server/catalog combination. |

For example, the pinned November 6 catalog contains Scene Studio **0.3.3**;
the November 30 snapshot contains **0.4.5**. Read the manifest at the selected
commit when identifying a package. A README on main may describe features absent
from the installer-selected version.

Ordinary installer reruns retain an existing staged catalog and password. Use
App Loader's update workflow to review package changes. This page changes no
image, catalog or companion selection and does not ask installations to upgrade.

## Readiness and verification are separate

Publishing a snapshot, installing a package, connecting a provider and completing
a workflow establish different things. Public package audits may be pending;
inspect the record for the package and version in question. For example, the
November 30 snapshot's [Scene Studio audit](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audits/scene-studio.json)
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

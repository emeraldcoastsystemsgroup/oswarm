# Public product and distribution strategy

Review date: November 30, 2026. Catalog status updated December 1, 2026.

oswarm is presented as a self-hosted workspace for applications, their specialist
assistants, Jarvis and supported computers connected through Orbit. People
should be able to understand a useful workflow before encountering runtime
architecture or source-development instructions.

## Repository roles and source boundaries

| Surface | Role and decision |
| --- | --- |
| `oswarm` | Primary public product, installation, application-selection and operating documentation. Start new users here. |
| [oswarm-apps](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) | Public native catalog snapshots from the hourly host job. GitHub Actions is disabled. |
| `oshal-apps` | Preserve historical catalog history and existing installer references, including native-era snapshots already published there. |
| `oswarm-releases` | Versioned downloads and checksums, linked back to setup and compatibility guidance. |
| `oshal` | Publish a clearly separated current kernel manual under `docs/kernel`, while preserving the older source distribution, historical docs and licence. Direct current installation to `oswarm`. |
| Private kernel and application source | Keep development source/history private; publish reviewed documentation and selected application artifacts through their normal paths. |

The maintained application source being private is consistent with this strategy:
the sanitized export is the intended consumption surface. Making the development
source public would expose more than the intended packages and is unnecessary.
The earlier catalog mixed native-era exports with inherited source-runtime
instructions. The public native channel has independent history and its own authoring guide.

The [Git and catalog strategy](git-and-catalog-strategy.md) defines the source
branch/PR flow, sanitized publication, public contributions and installer-release
promotion. Native releases use a clean export repository rather than replacing
historical catalog commits. The maintained private application repository remains
the single source trunk.

Technical identifiers retain `oshal` where the implementation uses it. Do not
infer runtime age from an environment variable or manifest filename. Keep the
legacy source licence, current binary terms and individual package/dependency
terms distinct; product documentation does not relicense any artifact.

## Public reading paths

| Reader | Path to a concrete result |
| --- | --- |
| Prospective user | [Product](product.md) → [application product pages](applications/catalog/README.md) → requirements and version boundaries. |
| First installer | [Getting started](getting-started.md) → provider connection → App Loader → one small application workflow. |
| Computer user | [Orbit](orbit.md) → supported connection and permission setup → verify the requested action's actual result. |
| Operator | [Everyday operations](operations/everyday.md) → [backup/restore](operations/backup-and-restore.md) → versioned update decision. |
| Application author | [Authoring](applications/authoring.md) → public native guide/example → real disposable install/reload test → normal source/publication gates. |

Application pages explain purpose, first workflow, connections/resources, access,
saved data and lifecycle, and evidence scope. Groups and experience shells point
to their owners; background services explain their activation and result rather
than promising a screen. Scene Studio's saved project editing and Orbit control
of an open desktop Blender remain separate workflows.

## Findings and release decision

The public installer selects server image 0.7.1 and a November 6 catalog, while
the reviewed November 30 catalog contains newer application versions. Public
GitHub Orbit downloads identify 0.7.40; workspace-served companion feeds can be
newer. The website's run-local instructions also refer to older downloads and
developer setup. Those surfaces must not be treated as one tested release train.

The immediate distribution decision is to retain the installer pins and publish
[the measured release result](release-validation-2026-11-30.md), with an exact
per-application default-versus-snapshot matrix. This preserves installation
compatibility while making the release boundary visible. It avoids promoting a
moving catalog or a workspace-only companion release without public artifacts
and relevant workflow results.

The website remains useful for the visual product tour. Use the repository's
current installation guide and named release assets for installation decisions;
the site's historical run-local page was not deployed or rewritten by this work.
The account's general company bio remains appropriate to its broader work; the
product repository descriptions and entry points carry the oswarm narrative.

## Keeping this accurate

The [architecture manual](architecture/README.md), [visual process library](processes/README.md)
and [diagram gallery](../diagrams/README.md) explain the product without a source
checkout. Public `oshal/docs/kernel` carries reviewed kernel chapters and graphics
alongside its historical source material. Follow the [documentation standard](maintaining-documentation.md)
to update these related surfaces together when behavior changes.

When application behavior changes, reconcile its source product documentation
and public product page in the same delivery. Keep generated catalog tables
generated. Preserve historical results under their exact version identities.
Publishing an audit as pending must not be rewritten as a passed workflow.

A release promotion should name the public image digest, catalog commit,
application versions, companion/add-on artifacts where used, platform,
completed workflows and limitations. Attach upgrade, retained-data and rollback
results relevant to that promotion. Keep the existing publication and test gates
enabled; record scoped checks as scoped. Documentation checks do not certify all
application/provider/engine behavior.

The [completion ledger](public-product-completion.md) connects this review to its
published changes and verification receipts.

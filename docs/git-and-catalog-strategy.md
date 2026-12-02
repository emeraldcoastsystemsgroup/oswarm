# Git repositories, application publication and releases

The [native application catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) is public and accepts anonymous read access.
The hourly host job runs in public mode with GitHub Actions disabled. The
[initial private validation](validation/2026-11-30-native-catalog.json) records
the staging checks before the owner made the catalog public.

The maintained application source is private. Reviewed native catalog
snapshots use the public `oswarm-apps` repository. Historical `oshal-apps`
snapshots remain available for installers that select them.

## Source, catalog and supported installation are separate

| Layer | What changes there | How users identify it |
| --- | --- | --- |
| Private application source | Maintained package implementation, tests and documentation; source branches and PRs. | Maintainers' source commit and review record. |
| Public `oswarm-apps` | Sanitized native snapshots with independent history. | Catalog commit, manifests, pending audits and publication receipt. |
| Historical public `oshal-apps` | Preserve earlier catalog history and installer references. This channel contains both older and native-era exports. | Its existing immutable commits and their own version boundaries. |
| Public `oswarm` | Product/installation/operation docs and reviewed installer selections. | Distribution commit, immutable image digest and pinned catalog commit. |
| Public `oswarm-releases` | Named downloadable companion artifacts and checksums. | Release tag, exact asset and SHA-256. |
| Public `oshal` | Current code-free kernel manual under `docs/kernel`, alongside preserved older source and historical docs. | The manual states the native release boundary; old source retains its own history/licence. New installations use `oswarm`. |

The private application source does not need to become public. The current
native kernel also stays private and ships as a binary image under its existing
terms. Public application code, legacy source and dependencies keep their own
existing terms.

## Maintainer delivery flow

1. Change the authoritative application source on its normal development branch.
   Reconcile the manifest, implementation, tests and product/setup docs together.
2. Run its required scoped validation with the actual prerequisites available.
   Keep the hooks enabled and preserve the distinction between a scoped result
   and the full scheduled suite. Missing required checks block the push.
3. Push and merge through the source repository's PR process.
4. Run the native publishing job from merged source. It cuts from `origin/main`,
   applies the explicit export policy, refuses excluded packages/identifiers/secrets,
   and adds one independent snapshot to the native catalog's own history.
5. Verify the resulting catalog commit and important entry points. Link docs to
   a fixed catalog commit when describing a particular version. An audit exported
   as pending remains pending.

The publisher is `scripts/publish-store.sh` in the maintained source. Its
`--dry-run` performs the cut and gates without pushing. A local systemd user job
checks merged source hourly; no Actions runner or billed workflow is used.
Uncommitted source work and private development history are not its input.
Never replace this process with a force-push of private history.

## Export and privacy boundary

The native export includes explicitly approved catalog packages and public product/authoring
guides. It excludes internal plans, deployment evidence and screenshots, generated
documents, automation and runtime records. Credential files, private keys,
databases and symbolic links are refused. Binary and structured-data assets need
an explicitly reviewed hash; new applications also require publication approval.
Editing the marketplace alone cannot export a customer project. Changed assets cannot pass solely because a
text scanner cannot read them. Source-bound audits become truthful pending records.

The job verifies the destination repository and its expected public visibility,
checks that Actions is disabled, scans the final tree and complete catalog
history with a pinned scanner, and proves the scanner read nonempty input. It
uses the host's existing Git credential helper; tokens never enter remote URLs,
source files, export contents or job configuration. Runs are serialized and leave
private nonsecret receipts. A failed gate stops the push.

The owner controls the repository’s visibility. The host configuration
explicitly expects `public`, and a mismatch stops the job before it pushes.

## Public contributions and durable documentation

Users can browse the native catalog, open an issue or propose a patch using the public
repository. Maintainers reconcile accepted public changes into the
authoritative source before the next export. Apply reviewed content; do not
merge an entire private history into the public repository or treat the public
export as a second independent application trunk.

The source's `PRODUCT-GUIDE.md`, native authoring guide and first-use documentation
travel through the export. The distribution owns the browsable product pages and
operating guides. Update both when a user-facing behavior changes. Public-only
edits to an exported file can be replaced by the next source snapshot, which is
why source preservation is part of this delivery.

## Publishing a catalog does not promote installer defaults

The native catalog's main branch is a moving snapshot. The installer selects a
specific reviewed commit; a newly published directory is available for review
without silently replacing that selection. Existing staged catalogs are retained
on ordinary installer reruns.

Before promoting a new default combination, identify the public image digest,
catalog commit, package versions and companion/add-on artifacts used. Run the
relevant installation, upgrade/retained-data, access, dependency, application
workflow and rollback checks. Publish the results and limitations, then update
the Bash and PowerShell installer pins together through the distribution's normal
gate and PR path. A development host's running build alone is insufficient.

The [November 30 validation](release-validation-2026-11-30.md) records the tested
scope of the current default combination. The [application matrix](applications/catalog/README.md)
separates those default package versions from the newer documented snapshot.
This documentation delivery keeps the existing default selections.

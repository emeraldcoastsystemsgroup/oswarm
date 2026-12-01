# Git repositories, application publication and releases

**Staging status:** the [native catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps)
is populated **privately** and its hourly host publishing job is active. GitHub
Actions is disabled. Source gates, remote read-back, complete-history scanning and
an unchanged-source rerun are recorded in the [publication receipt](validation/2026-11-30-native-catalog.json).
The owner controls public visibility. Existing public catalog and installer
references remain usable.

The maintained application source stays private. Native catalog snapshots have a
clean, separate home: **`oswarm-apps`**, initially private for owner review.
Only the owner makes that repository public. The publishing job does not change
visibility and uses no GitHub Actions. Historical public `oshal-apps` snapshots
and existing installer references remain available.

## Source, catalog and supported installation are separate

| Layer | What changes there | How users identify it |
| --- | --- | --- |
| Private application source | Maintained package implementation, tests and documentation; source branches and PRs. | Maintainers' source commit and review record. |
| Staged `oswarm-apps` | Sanitized native snapshots with fresh independent history; private until the owner publishes it. | Catalog commit, manifests, pending audits and publication receipt. |
| Historical public `oshal-apps` | Preserve earlier catalog history and installer references. This channel contains both older and native-era exports. | Its existing immutable commits and their own version boundaries. |
| Public `oswarm` | Product/installation/operation docs and reviewed installer selections. | Distribution commit, immutable image digest and pinned catalog commit. |
| Public `oswarm-releases` | Named downloadable companion artifacts and checksums. | Release tag, exact asset and SHA-256. |
| Public `oshal` | Current code-free kernel manual under `docs/kernel`, alongside preserved older source and historical docs. | The manual states the native release boundary; old source retains its own history/licence. New installations use `oswarm`. |

The private application source does not need to become public. The current
native kernel also stays private and ships as a binary image under its existing
terms. Public application code, legacy source and dependencies keep their own
existing terms. No repository is renamed, relicensed or made public by this work.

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

The job verifies the exact destination repository and its expected private
visibility, keeps Actions disabled, scans the final tree and complete catalog
history with a pinned scanner, and proves the scanner read nonempty input. It
uses the host's existing Git credential helper; tokens never enter remote URLs,
source files, export contents or job configuration. Runs are serialized and leave
private nonsecret receipts. A failed gate stops the push.

The owner reviews the private staged repository before publication. After the
owner changes visibility in GitHub, its private job configuration must explicitly
select `public`; until then the job refuses a visibility mismatch. The pipeline
never makes that change itself.

## Public contributions and durable documentation

Once the owner publishes the native catalog, users can inspect packages, open an issue or propose a patch without
private kernel access. Maintainers reconcile accepted public changes into the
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

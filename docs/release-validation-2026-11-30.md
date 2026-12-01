# Public release validation — November 30, 2026

The installer-selected public server and catalog passed the checks below on
Linux x64 in WSL Ubuntu 24.04 with Docker 29.1.3 and Compose 2.39.4. The published
Orbit npm module also completed enrollment, profile reading and idle polling
against that server. These are reproducible distribution and protocol results;
application workflows and desktop control have separate qualification scopes.

## Exact combination

| Component | Identity |
| --- | --- |
| Distribution tested | Public `oswarm` commit `c98debd` plus the acceptance scripts linked below |
| Server | `ghcr.io/emeraldcoastsystemsgroup/oswarm:0.7.1@sha256:1731a07d146774cb764a839cabf2dde20136d68c8fb67f292dbc9ecadf4febc4` |
| Server-reported revision | `46bbf14d1fcba72bdd30c273810e889948f88d1c` |
| Server `/version` fields | `kernel_version: 0.1.0`, `sdk_version: 1.0.0`; the image tag is a separate version identifier |
| Installer catalog | `3a0e0764f143472ac3f181bd0f98127cc23dd90b` |
| Companion artifact | [Orbit 0.7.40 npm archive](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.7.40) |
| Companion archive SHA-256 | `08fa2834068160c8fd3e1370e3d053bf7fa3c878ae4c33b9dbad412a1bf1f32e`, matched to the release's `SHA256SUMS.txt` |
| Example | Installer-staged `hello-oshal` **1.2.4**, copied to a distinct fixture identity with authentication required |

## Results

| Boundary exercised | Observed result |
| --- | --- |
| Public availability | Exact image pulled using an empty task-local Docker credential directory. |
| First install | Real server and database became ready; generated administrator password signed in; a wrong password was refused. |
| Catalog capture | Installer staged the selected commit and its 84 application manifests. |
| Secret files | Generated `.env`, `runtime.env` and `postgres.env` were mode 0600; catalog directories were readable. |
| Day-two operation | Status, stop, start and restart passed; readiness was checked after restart. |
| Installer rerun | Existing password and test data were retained. |
| Native authoring | Read-only custom source discovery, explicit trust confirmation, artifact preview, explicit installation confirmation and installation passed. Missing confirmations were refused. |
| Actual package execution | The sandboxed example returned its JSON identity and HTML page; an anonymous business-route request was refused. Reload succeeded and the route responded afterward. |
| Published Orbit protocol | Unmodified compiled `computer-link.js` from the checksum-verified archive enrolled a fixture, wrote a mode-0600 credential, read its real profile and polled the real queue with control disabled. |
| Removal | Installer purge left no owned containers, volumes or installation directory. The authoring test independently checked removal of its own containers and volumes. |

The [machine-readable receipt](validation/2026-11-30-native-package.json) records
the authoring and Orbit protocol checks without credentials or personal data.
The installer result is preserved in a [sanitized receipt](validation/2026-11-30-installer.json).
The tests used generated credentials and owned disposable resources. No existing
workspace, connected computer or running service was changed.

## Reproduce

Use a checkout of this distribution, Git, Python 3, Node 24, Docker and Compose
on a Linux x64 test host. Choose unused test ports. The scripts create their own
installation directories and Compose projects; they remove those test resources.

```sh
bash scripts/test-install.sh
python3 scripts/test-native-package-release.py
```

The second script writes `native-package-release.json` in your current directory.
For the companion protocol check, download and verify the named release archive,
unpack it and set `ORBIT_PACKAGE_DIR` to its `package` directory when running:

```sh
ORBIT_PACKAGE_DIR=/path/to/unpacked/package python3 scripts/test-native-package-release.py
```

The Python test supplies its own disposable session to
[test-orbit-release.cjs](../scripts/test-orbit-release.cjs); use that orchestrated
path. No desktop commands are admitted. The first native fixture attempt used
unreadable source files; granting read access to that nonsecret fixture catalog
resolved discovery. The final script includes those permissions.

## What this qualifies

This qualifies the named Linux installer lifecycle, native example execution and
the named companion's basic server protocol. It does not establish Windows/macOS
installation, Electron UI behavior, browser add-on installation, desktop Blender
control, AI/provider results or every application's engine and user workflow.
Those need their own versioned results. The [product pages](applications/catalog/README.md)
show the newer snapshot's package versions beside the default catalog versions.

The November 30 public catalog `850810a6` is newer than the installer pin; it was
reviewed for product documentation, not substituted into this acceptance result.
Program Instructions, for example, is absent from the default catalog and needs
its declared server capability. Scene Studio is 0.3.3 in the default catalog and
0.4.5 in that newer snapshot. A moving catalog's ready/active label or pending
audit is insufficient evidence for a different combination.

## Release decision

Keep the existing installer pins. Publish the validated scope and the application
version matrix so users can select deliberately. A future server/catalog/Orbit
promotion should attach its own exact artifact identities and relevant workflow
results before changing defaults. Use the existing [backup and rollback guide](operations/backup-and-restore.md)
for operational changes; ordinary installer reruns are not a catalog migration.

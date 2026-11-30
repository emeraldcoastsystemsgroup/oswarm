# Everyday server operations

Use these commands for a server installed with the Docker installer. For a local
Kubernetes installation, use [its own launchers and commands](../../install/kubernetes/README.md).
Run management commands on the server computer.

## Check status and logs

Linux or macOS, with the default installation folder:

```sh
~/oswarm/oswarm.sh status
~/oswarm/oswarm.sh logs
```

Windows, in PowerShell:

```powershell
& "$env:USERPROFILE\oswarm\oswarm.ps1" status
& "$env:USERPROFILE\oswarm\oswarm.ps1" logs
```

If you selected a different installation folder, use its launcher and the
`--dir` / `-Dir` option. Do not create a second installation to repair the first.
For deeper application diagnostics, read [runtime logging](runtime-logging.md).

The default local readiness and build identity endpoints are:

```sh
curl --fail http://127.0.0.1:38788/readyz
curl --fail http://127.0.0.1:38788/version
```

On Windows, use `Invoke-RestMethod` with either URL. Adjust the port to your
installation. Readiness confirms the server's startup state; separately verify
your AI connection, application and computer integration.

## Start, stop and restart

The launcher accepts `start`, `stop` and `restart` in the same position as `status`.
A stop retains the installation's data. Expect active requests to be interrupted
when you stop or restart the server; choose an appropriate time.

For example:

```sh
~/oswarm/oswarm.sh restart
```

```powershell
& "$env:USERPROFILE\oswarm\oswarm.ps1" restart
```

Orbit's [Server controls](../orbit.md#server-controls) can manage supported local
or SSH installations independently of the server's browser page.

## Keep configuration and backups together

The installation's `.env` holds settings such as its image, port and public URL.
`runtime.env` and `postgres.env` hold secrets. Store protected backups of those
files together with the database and persistent application files. The vault key
is required to recover sealed credentials.

Follow [backup and restore](backup-and-restore.md) before changing the server
image or important package versions. Record the current `/version` response,
image reference and catalog commit. Read the release's migration and rollback
instructions; changing the image back does not undo database changes.

Use the [installer's upgrade procedure](../installation.md#day-to-day)
for the chosen installation. Applications use the separate App Loader update
workflow. The [release notes](../../CHANGELOG.md) identify the published default
image and installer changes.

## Removal

For Docker installations, ordinary `uninstall` removes containers and retains
data; adding the purge option deletes the retained installation data. Dedicated
local Kubernetes removal has a different contract described in its guide.
Review backups and the exact installation directory before removing anything.

For an operational problem, follow [troubleshooting](../troubleshooting.md) and
collect the information in [support](../support.md).

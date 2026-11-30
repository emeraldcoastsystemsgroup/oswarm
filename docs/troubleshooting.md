# Troubleshooting a public installation

First identify which part failed: server startup, sign-in, a provider, an
application, or a connected computer. Keep the exact error text and versions.
Use [the support checklist](support.md) when you cannot resolve it.

## The workspace does not open

Run the installation's `status` and `logs` commands from
[everyday operations](operations/everyday.md). Check that Docker is running and
that you used the address and port printed by the installer. For local Kubernetes,
run its `open` command again if the terminal maintaining the connection closed.

On the server computer, try `/readyz` and `/version` at the installation address.
If they fail too, keep the startup error from the logs. If they work locally but
another computer cannot connect, check the reachable workspace URL and reverse
proxy using [exposing an installation](installation.md#exposing-it).

An address starting with `127.0.0.1` reaches only the computer making the request.
Do not use it on a second computer to refer to the first one's server.

## Windows or Docker setup stops

Finish the WSL restart or Docker Desktop prompt the installer requested, then run
the same installation command again. Preserve the original installation directory.
Check available CPU, memory and disk against the current
[installer requirements](installation.md#requirements-the-installer-checks).

For an image download error, check registry/network access and the exact error.
For an architecture or revision mismatch, keep the refusal and the selected image
reference. Do not replace a pinned digest with a guessed value to make it start.
The [installation troubleshooting](installation.md#troubleshooting) covers these
specific installer messages and Linux sandbox setup.

## I cannot sign in

Use the account name and password printed by the completed installation, at that
installation's address. Re-running installation preserves an existing password.
Do not assume a new password was created by a second run. Keep authentication
errors with their time; omit passwords, bearer tokens and cookies from reports.

For Google or Microsoft sign-in configured by an operator, check the actual
registered callback URL and the settings in [OIDC setup](operations/oidc.md).
Local account sign-in and provider-based sign-in are separate setup paths.

## The assistant does not respond

The public Docker template starts with `noop` / `noop-1`. Configure a real AI
connection and select an available model. Check whether the error is a missing
connection, provider refusal or a timeout, then retry a small request. A successful
server health check does not verify a hosted provider or local model.

For a local model, use the explicit endpoint and network configuration in
[the sandbox guide](security/sandbox.md#local-model-network). The server container's
loopback address does not refer to a model on the host computer.

## An application is missing, blocked or cannot save

Check the selected catalog commit, package version, installation result and the
person's assigned application roles. Read any missing-dependency message before
changing permissions. Then check that the application's required connection is
configured for that person.

Try its smallest manual workflow and record where it fails. The
[application guide](applications/using-applications.md) separates catalog,
installation, access, connection and inference problems. Avoid deleting the
database or application's stored data as a troubleshooting shortcut.

## Orbit connects but a browser or desktop action fails

Check the workspace address, sign-in, computer-control permission and the browser
or program integration on that computer. Browser actions need the release's
browser integration; a desktop program may need its own add-on or supported
accessibility bridge. The release-specific setup and verification scope are in
[Orbit setup](orbit.md).

Record the desktop program or browser version, Orbit version, operating system,
whether the integration reports connected, and the exact requested action.
Application discovery, permission to control and successful execution are
separate checks. A program having a shortcut does not establish that Orbit can
invoke that shortcut through the active integration.

## The docs mention something I cannot find

Check the document's release scope against your server, catalog and Orbit
versions. Public application source can be newer than the installer's catalog
snapshot. If a page requires a private repository or an unavailable source CLI,
report the link and the task you were trying to complete as a documentation issue.

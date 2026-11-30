# Your first oswarm workspace

This guide takes you from a new installation to a working assistant and your first
application. You can follow it using the published installers and images; a kernel
source checkout is unnecessary.

## 1. Choose what to install

| Component | Where it runs | What it does |
| --- | --- | --- |
| Swarm server | A computer or server you manage | Hosts your workspace, accounts, applications and stored data. |
| Orbit | Each supported computer you want to connect | Connects that computer and its supported browser/application controls to your workspace. |
| Applications | Installed into your Swarm | Add a particular workspace or task, such as documents, creative tools or a calendar. |

Start with the server. You can use its browser applications before connecting a
computer with Orbit. See [the product overview](overview.md) for the parts and
[installation](installation.md) for platform requirements and verified release scope.

## 2. Install the server

For a Docker installation on Linux or macOS:

```sh
curl -fsSL https://oswarm.ai/install.sh | bash
```

For Windows, open PowerShell:

```powershell
irm https://oswarm.ai/install.ps1 | iex
```

The installer prepares Docker when needed, PostgreSQL, the server, an initial
administrator account and a reviewed application catalog. Follow any operating
system or Docker Desktop prompts. If Windows requires a restart, finish it and
run the same command again.

Save the workspace address, administrator name and generated password printed at
the end. The default Docker address is <http://127.0.0.1:38788/login>. If you chose
a different port, use the printed address.

For a dedicated local Kubernetes installation, follow the separate
[Kubernetes guide](../install/kubernetes/README.md). For an existing cluster, see
[Terraform](../terraform/README.md). Use the management commands for the installation
you chose.

## 3. Sign in and connect an AI provider

Open the printed address and sign in with the initial account. Open **Connections**
and add the AI provider you intend to use. The default installation starts with
`noop`, a provider that produces no model answer, so a ready server alone does not
mean inference is configured.

Use the provider and model settings available in your installed version. Send a
small request, such as “Help me plan my day,” to check the connection before starting
a longer task. If it fails, keep the error and check the provider connection and
model selection. A provider can charge for requests independently of the server
software's licence.

The server seals saved connection credentials with its vault key. Include that key
in your protected backups; see [configuration](configuration.md).

## 4. Install one application

Open **App Loader**, check the catalog source and commit, and choose an application
that fits a task you want to do. Read its description, requirements, dependencies
and readiness status before installing it. Preview the installation, then install
and assign the appropriate application access to your account.

Open the application and try its ordinary manual workflow first. Connect any
services it requires, create a small record or document, and reopen it to check
that it saved. Then try its assistant with that record open.

Installation, access assignment, a connected external service and a working AI
provider are separate requirements. The [application guide](applications/using-applications.md)
explains how to check each one.

## 5. Connect a computer when you need its controls

Download Orbit from the [installation page](https://oswarm.ai/run-local/#orbit).
Enter the workspace address reachable from that computer, sign in, and complete
Computer setup. Browser control also needs the browser integration offered by your
Orbit release and the browser's own installation confirmation.

`127.0.0.1` means the computer you are currently on. An Orbit on another machine
cannot reach your server through that machine's loopback address. Configure a
reachable HTTPS workspace address using [the installation guide](installation.md#exposing-it).

Read [Orbit setup](orbit.md) before enabling control. A server application and a
desktop program with a similar name are different integrations; installing a
catalog application does not install or connect that desktop program.

## 6. Keep the installation recoverable

Check [everyday operations](operations/everyday.md) for status, logs and lifecycle
commands. Keep a protected copy of your installation configuration, secrets,
database and persistent files using the [backup guide](operations/backup-and-restore.md).

For a failure, start with [troubleshooting](troubleshooting.md). For a report, use
[the support guide](support.md) so another person can reproduce it without your secrets.

# Frequently asked questions

## What do I install first?

Install Swarm, the server, then sign in and connect an AI provider. Install Orbit
on a computer when you want that computer's supported controls. Install workspace
applications through App Loader. [Start here](getting-started.md).

## Do I need the kernel source or a developer checkout?

No. The server is distributed as a container image; installers and deployment
templates prepare it. Public application packages are maintained separately in
[oshal-apps](https://github.com/emeraldcoastsystemsgroup/oshal-apps). The
[authoring entry point](applications/authoring.md) uses public resources.

## Is the server open source?

The files in this distribution repository use [Apache 2.0](../LICENSE). The server
image and binaries use a separate [binary licence](../BINARY-LICENSE.md), which
sets the terms for running, redistribution and hosting. Application licence
information must be checked separately. A public installer repository does not
grant source access or change the server's licence.

## Does installation include an AI subscription?

You supply your provider connection. The default `noop` provider does not generate
answers. Hosted provider charges and access are governed by that provider's
account. Local inference needs its own running service and explicit
[configuration](configuration.md#inference).

## Does self-hosted mean nothing leaves my computer?

Your installation hosts the workspace and its persistent data. Model and service
requests can go to the providers you connect. Orbit connects a computer with the
permissions you enable. See [the overview](overview.md#where-data-and-execution-live).

## Why can I see an application but not use it?

Catalog visibility, installation, dependency readiness and a person's application
roles are separate. A connected operation may also require that person's service
connection. Follow [the application guide](applications/using-applications.md).

## Does Orbit support every action in every desktop application?

Support depends on the operating system, program version, available bridge or
add-on and computer permissions. Discovering or binding an application does not
map every command in it. Use [Orbit setup](orbit.md) and provide the exact program
and attempted action when reporting a failure.

## Does a server update also update every application and computer?

The server image, application catalog, installed packages and Orbit have separate
versions and update paths. Use the server installer for the server and App Loader
for catalog/package changes. Check each release's compatibility and update notes.

## Can another computer use my local server address?

An address using `127.0.0.1` refers to the computer opening it. Configure a reachable
HTTPS workspace address for other computers; see
[network access](installation.md#exposing-it).

## What should I back up?

The database, persistent application files, installation configuration and secrets,
including the vault key. A container image is replaceable; it does not hold a
complete backup of your workspace. Follow [backup and restore](operations/backup-and-restore.md).

## Where do I ask for help?

[Support](support.md) explains where to report installation, application and
documentation problems and what information makes a report reproducible.

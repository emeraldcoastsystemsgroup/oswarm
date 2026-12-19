# oswarm

oswarm brings your applications, specialist AI assistants and connected computers into one
self-hosted workspace. Work with Jarvis across your day, learning, career and creative
projects, while each application keeps its own records and tools. Choose your AI providers
and connect supported computers through Orbit with permissions you manage.

[![A 34-second tour: a household's day, study games, a job search, a machine part gaining a hole in CAD Studio, and an Arduino circuit being solved.](docs/assets/tour.webp)](https://oswarm.ai/watch/launch-in-30-seconds/)

The tour shows the running product with sample data. With sound:
[the 37-second introduction](https://oswarm.ai/watch/launch-in-30-seconds/) or
[the five-minute film](https://oswarm.ai/watch/your-world-working/).

## See it

| | |
| --- | --- |
| [![Home: a week's schedule, the shopping list and recent work for a sample household.](docs/assets/screens/home.webp)](docs/assets/screens/home.webp) **Home** keeps the day, the lists and recent work together. | [![Little Monsters: three study games behind a warm-up question.](docs/assets/screens/little-monsters.webp)](docs/assets/screens/little-monsters.webp) **Little Monsters** has lessons, flashcards, games and a tutor. |
| [![Intelligent Career: new job matches and the state of every application.](docs/assets/screens/career.webp)](docs/assets/screens/career.webp) **Intelligent Career** scores openings against your own profile. | [![Intelligent Operations: the health of a server, its cluster and its databases, with two alerts.](docs/assets/screens/operations.webp)](docs/assets/screens/operations.webp) **Intelligent Operations** follows an alert down to its cause. |
| [![CAD Studio: a mounting plate with five holes, its feature tree and its revisions.](docs/assets/screens/cad-studio.webp)](docs/assets/screens/cad-studio.webp) **CAD Studio** rebuilds solid geometry (Open CASCADE) with each feature. | [![Circuit Lab: the current through an LED over time, and the solver's readings.](docs/assets/screens/circuit-lab.webp)](docs/assets/screens/circuit-lab.webp) **Circuit Lab** compiles the sketch and solves the circuit with ngspice. |

All people and records in these pictures are samples. CAD Studio and Circuit Lab use engine
containers of their own; see [engineering applications](#engineering-applications-on-a-fresh-install).

## What you can use it for

| Part of your day | Applications to explore | Work they support |
| --- | --- | --- |
| Home and everyday life | Calendar, Smart Home and Marquee | Organize your day, find connected devices and plan what to watch. |
| Learning | Little Monsters | Lessons, practice, flashcards and a tutor working with class materials. |
| Work and opportunity | Intelligent Career, Intelligent Trades, Finance, Business Ledger and Intelligent Operations | Organize a job search, test quant strategies in a paper book, manage household money and double-entry books, and investigate operational alerts. |
| Create and make | Create, Presentations, Scene Studio and CAD Studio | Work on images, decks, 3D scenes (including desktop Blender over Orbit) and engineering documents in the applications that own them. |

These are examples from the application catalog. Availability depends on the server version,
selected catalog, application access and required connections. Read the
[product guide](docs/product.md) for example workflows and the
[published-component guide](docs/releases-and-compatibility.md) for version boundaries.
See the [films](https://oswarm.ai/watch/) for more of the workspace in use.

## How it fits together

![Product map: applications hold the work, Jarvis and specialists assist, and Orbit connects permitted computers over the native kernel.](docs/assets/workspace-at-a-glance.svg)

Explore [the architecture and kernel manual](docs/architecture/README.md),
[visual process flows](docs/processes/README.md) and [diagram gallery](diagrams/README.md)
for a guided explanation of how the product works.

## The workspace and this repository

**Swarm** runs the server. **Jarvis** is its workspace assistant; applications can provide
their own specialists. **Orbit** connects a supported computer and browser. Install
applications from the public catalog as you need them. The guided server installer prepares
the database; you supply your AI provider connection.

This repository is the distribution: the installers, the Kubernetes templates, the Terraform
module and the documentation. The kernel ships only as a published container image,
`ghcr.io/emeraldcoastsystemsgroup/oswarm`; its source code is not part of this repository.

## Start here

| You want to… | Read |
| --- | --- |
| See the product and example workflows | [Product guide](docs/product.md) |
| Find the current distribution and distinguish legacy resources | [Repository and release guide](docs/releases-and-compatibility.md) |
| Understand the server, Jarvis, applications and Orbit | [Product overview](docs/overview.md) |
| Set up your first working workspace | [Getting started](docs/getting-started.md) |
| Choose and install applications | [Application product pages](docs/applications/catalog/README.md), [using applications](docs/applications/using-applications.md) and [native application catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) |
| Connect a computer | [Orbit setup](docs/orbit.md) |
| Build an application using public resources | [Application authoring](docs/applications/authoring.md) |
| Check status, troubleshoot or report a problem | [Operations](docs/operations/everyday.md), [troubleshooting](docs/troubleshooting.md), [support](docs/support.md) |

See [all documentation](docs/README.md), [common questions](docs/faq.md) and
[release downloads](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases).

**Licensing.** The oswarm server and Orbit releases offered under
[BINARY-LICENSE.md](BINARY-LICENSE.md) are free to download and run for personal, non-commercial use on machines you control; business use needs a commercial licence.
The binary licence also restricts redistribution, resale, sublicensing, hosting for others,
modification and reverse engineering. Only the files in this repository (installers,
templates, Terraform and documentation) are under the Apache License 2.0 in [LICENSE](LICENSE).
Previously published releases retain their original licences; check the licence supplied
with your exact release. Orbit's Blender add-on keeps the licence named in its own manifest.
Commercial terms: oss@oswarm.ai.

## Quick start

There are two installations: **Swarm** runs your server; **Orbit** connects a
computer you want to control to that server. Install Swarm once, then install
Orbit on each computer you want to connect.

Two npm commands install the server:

```sh
npx oswarm@0.7.2 docker
npx oswarm@0.7.2 kubernetes
```

Use the first for Docker Compose or the second for a dedicated local Kubernetes
cluster. Both include account and database setup. Node.js 22.12 or later is
required only when you choose the npm entry point. The prepared Kubernetes
bootstrap commands supply a verified private Node runtime when needed:

```sh
# Linux
curl -fsSL https://oswarm.ai/install-kubernetes.sh | bash
```

```powershell
# Windows
irm https://oswarm.ai/install-kubernetes.ps1 | iex
```

No global Node installation or permanent PATH edit is needed. Read the [Kubernetes guide](install/kubernetes/README.md)
for local connection and server management commands.

One command installs the dependencies and the product. Linux or macOS, in a terminal:

```bash
curl -fsSL https://oswarm.ai/install.sh | bash
```

Windows, in PowerShell:

```powershell
irm https://oswarm.ai/install.ps1 | iex
```

It installs Docker when it is missing (Docker Engine with Compose on Linux, through Docker's own
install script; Docker Desktop on macOS and Windows), the application sandbox policy on Linux
hosts with AppArmor, then the product: the kernel image, PostgreSQL, the administrator's first
password, the kernel, and the public application catalog staged at a reviewed commit. It ends by
printing the sign-in address, the administrator name and the generated password, and opens the
browser. Then sign in, add an AI provider in Connections, and install applications in the App
Loader.

The same scripts live in this repository, [install/install.sh](install/install.sh) and
[install/install.ps1](install/install.ps1); run from a checkout, `install/install.sh` uses the
files beside it instead of downloading them. Settings, everyday commands, the Compose procedure
by hand, Windows and Kubernetes: [docs/installation.md](docs/installation.md).

**Server image.** The installer pulls the server image `ghcr.io/emeraldcoastsystemsgroup/oswarm:0.7.1` from GitHub Container
Registry, pinned by its digest, for AMD64 or ARM64, and checks its architecture and source
revision before it starts it. The pinned values are in
[install/docker/image-release.env](install/docker/image-release.env). Advanced installations
can still set `OSWARM_IMAGE` to an image they manage.

**Terraform.** [terraform/](terraform/README.md) installs the same image on an existing
Kubernetes cluster with `terraform apply`.

**Connect a computer.** Download Open Swarm Orbit separately from the
[installation page](https://oswarm.ai/run-local/#orbit) or directly from
[release downloads](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases)
(**Orbit 0.9.4** for Windows x64 with the Windows Blender add-on bridge, and
**Orbit 0.7.40** for Linux). Its Computer setup guides you through your workspace
address, your own sign-in, control permission, and browser connection. See
[the Orbit guide](docs/orbit.md) for Windows Blender setup, browser consent and
local or SSH server controls.

## What you get

- **Applications** staged at the installer’s reviewed catalog commit and activated per
  person in App Loader. Browse the [native application catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps)
  for current package docs. Each runs in its own
  Bubblewrap sandbox with private namespaces; a call ends at 60 seconds.
- **Jarvis**, the assistant: conversation, briefings, package tools it proposes and you
  confirm, voice, vision, and Stream Master ambient transcripts and review routes.
- **People and access**: local accounts, invitations, roles and per-application assignment;
  sign-in with Google or Microsoft when you configure an identity provider.
- **Connections** to AI providers and services. Credentials are sealed in the kernel's vault
  and never handed to a model.
- **Tickets, workflows and schedules**, with a Workflow Studio that compiles what you draw into
  queues the kernel runs.
- **Operations**: readiness and version endpoints, a logs screen, Prometheus metrics, backup
  and restore, a test lab for the applications you run.

## Documentation

- [docs/README.md](docs/README.md): the index.
- [docs/installation.md](docs/installation.md) and [docs/configuration.md](docs/configuration.md).
- [docs/architecture/](docs/architecture/), [docs/applications/](docs/applications/),
  [docs/operations/](docs/operations/), [docs/security/](docs/security/), [docs/ux/](docs/ux/).

## Engineering applications on a fresh install

Engineering owner setup is under release validation and is **not in the current public image and catalog defaults**. Use it only from a reviewed installer checkout with an explicitly validated managed-runtime image and its corresponding published catalog commit:

```sh
: "${OSWARM_IMAGE:?set the validated managed-runtime image}"
: "${OSWARM_CATALOG_COMMIT:?set its published catalog commit}"
export OSWARM_IMAGE OSWARM_CATALOG_COMMIT
bash install/install.sh --owner-apps engineering
```

The reviewed selection is Design Studio, CAD Studio, Circuit Lab, Embodied, Aero Lab and Scan to Print. A comma-separated subset is also accepted. Their exact current roles are previewed and applied to the initial local owner through the normal assignment API; other people and unselected applications receive no assignment. Engine images prepare on first use, with progress in the application.

This option applies only to a new installation. Re-running the installer and upgrading an existing installation preserve passwords and assignments and do not provision new owner roles. Without the option, the ordinary catalog installation keeps its existing access behavior. The public default image and catalog must carry ADR-207 before this mode can be used; the feature does not change those release pins by itself.

For release validation (Docker, Python 3, Node and Playwright required), `scripts/test-engines.sh` installs into an empty directory, provisions the selected owner, signs in with its generated password, and performs real engineering work. `OSWARM_CATALOG_COMMIT`, `OSWARM_CATALOG_URL` and `OSWARM_ENGINE_MIRROR` allow a reviewed unpublished catalog archive and registry mirror to be tested before publication. Mirrors still verify the declared image digests.

## Requirements

A machine with at least 2 CPUs, 8 GB of system memory (4 GB free for the two containers), and
10 GB of free disk: Linux with systemd (Ubuntu 22.04 or later, Debian 12, Fedora), macOS 12 or
later, or Windows 10/11 with virtualization enabled. The installer brings Docker (Engine 24+
with Compose v2, or Docker Desktop) and, on Linux hosts with active AppArmor, the `oshal-bwrap`
profile.

Engineering engines require additional memory while running and about 6 GB of disk for the five engine images. On an ADR-207 kernel they download on first use, so applications that are never used do not consume that space.

## About the name

The product is oswarm. The kernel's technical identifiers keep its internal name, `oshal`: the
`OSHAL_*` environment variables, the `oshald` binary, `oshal-app.yaml` manifests, the
`/var/lib/oshal` state directory and the `oshal-bwrap` sandbox profile. They are not going to be
renamed, so documentation uses them as they are.

## Licence

The contents of this repository are licensed under the [Apache License 2.0](LICENSE). Server
and Orbit releases offered under [BINARY-LICENSE.md](BINARY-LICENSE.md) use those separate
binary terms; previously published releases retain their original licences.
Security reports: [SECURITY.md](SECURITY.md).
Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).

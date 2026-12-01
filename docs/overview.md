# How oswarm fits together

![The browser reaches the native kernel, which admits application work, retains scoped state and connects configured providers, services and Orbit.](../diagrams/workspace-architecture.svg)

For the complete explanation, open the [kernel manual](architecture/README.md)
or follow the [visual process library](processes/README.md). The image maps logical
responsibilities; the [deployment view](architecture/native-kernel.md#deployment-without-a-source-checkout)
shows how the published Compose installation groups them.

For application examples and the product tour, start with [the product guide](product.md).
For current distribution and legacy repository roles, read
[releases and compatibility](releases-and-compatibility.md).

oswarm gives a household, team or company a self-hosted workspace for AI-assisted
applications. Jarvis is the workspace assistant. Applications add their own tools,
interfaces and saved records. Orbit connects supported computers to the workspace.

## The parts you operate

| Part | Responsibility | What you set up |
| --- | --- | --- |
| Server | Serves the browser workspace, admits requests, loads applications and coordinates work. | Install the published container image and keep it backed up. |
| PostgreSQL and persistent storage | Keep accounts, application data, uploaded files and runtime state. | The installer prepares them; retain both database and files. |
| AI provider | Supplies model responses. | Add your connection and choose models supported by your installation. |
| Application catalog | Supplies separately installable packages. | Review a catalog revision and install the packages you need. |
| Orbit | Connects a particular computer, its local permissions and supported controls. | Install on that computer and sign in to your workspace. |
| External services | Supply data or actions, such as a connected account. | Configure the connection required by the application. |

The normal request starts in the browser workspace. The server checks the signed-in
person's access and calls the installed capability or application. A request that
needs model reasoning uses a configured provider. A request that needs a person's
connected computer also needs Orbit online with the appropriate control permission.
The [conversation policy](architecture/jarvis-conversation-policy.md) describes
application handoffs and background work in more detail.

## Applications, access and connections

An application is a package with an `oshal-app.yaml` manifest and its own code and
resources. Packages can declare dependencies, interfaces, tools and application
roles. The server loads those declarations. Installing a dependency makes that
component available; it does not assign a person permission to use it or connect
an external account on their behalf.

Jarvis can work with the capabilities available to the person asking. An
application's own assistant uses that application's context. For a practical setup
sequence, see [using applications](applications/using-applications.md).

## Where data and execution live

The server's database and persistent volume belong to your installation. Saved
provider credentials are sealed using its vault key. Applications execute within
the platform's declared runtime and sandbox boundaries. Connected service requests
and model requests can leave your server, according to the services you configured;
self-hosting the workspace does not make a hosted provider run locally.

Local model endpoints need explicit configuration. Read
[configuration](configuration.md) and [the sandbox and network guide](security/sandbox.md)
before adding one. Back up the database, persistent files and secrets together;
an image download alone cannot restore your workspace.

## Public repositories and the server distribution

| Repository | What you will find |
| --- | --- |
| [oswarm](https://github.com/emeraldcoastsystemsgroup/oswarm) | Installers, deployment templates, Terraform and public documentation. |
| [oshal-apps](https://github.com/emeraldcoastsystemsgroup/oshal-apps) | Public application packages, manifests, package READMEs and authoring resources. |
| [oswarm-releases](https://github.com/emeraldcoastsystemsgroup/oswarm-releases) | Downloadable release assets and their checksum files. |

The server is distributed as a published image. Its source is maintained separately
and is not included in these installation instructions. You do not build the
server to install applications or operate the published distribution.

The files in this distribution repository use [Apache 2.0](../LICENSE). The server
image and its binaries use [the binary licence](../BINARY-LICENSE.md). Review the
licence information for an application separately. Technical names such as
`oshald`, `OSHAL_*` and `oshal-app.yaml` keep their existing spelling.

## Versions matter

The server image, installer, application catalog and Orbit have separate versions.
A package in the catalog's current branch may need capabilities newer than your
installed server. The installer records a reviewed catalog commit and pins its
default image. Read the [release notes](../CHANGELOG.md) and a package's requirements
before updating one component. A source revision named in an image's metadata is
an identity for that build, not an instruction to fetch private source.

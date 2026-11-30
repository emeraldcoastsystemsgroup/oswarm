# Start building an application package

Application development happens in public package code. Operating the published
server or authoring a package does not require access to the private kernel source.
This page points to the public examples and contracts you can use from an installed
distribution.

## Current runtime and historical examples

Use [the repository and compatibility guide](../releases-and-compatibility.md)
to distinguish the current native distribution from historical core CLI and
in-process loader examples. The public catalog includes current application work;
historical instructions do not define the current server runtime.

The current distribution's server is a native executable. Application JavaScript
runs through the package bridge in the declared sandbox. A route module in a
package is not an instruction to mount Express inside the kernel. Declare the
package's routes, capabilities, dependencies and access in its manifest and use
the installed loader's admission result. Read [package egress](../architecture/package-egress.md)
for the network contract and [dependencies](../reference/application-dependencies.md)
for component and access rules.

A historical `scripts/oshal-app.js` command, a reference to
`ManifestRouteMounter`, or a build requiring the legacy core's TypeScript source
belongs to that older development path. Start current work from public package
files and an identified server image. Run the package's documented tests, then
exercise installation and a user workflow on a separate test installation of
that image. Record both results with the exact package and catalog versions.

## Read the public package resources

| Resource | Use it for |
| --- | --- |
| [Public catalog](https://github.com/emeraldcoastsystemsgroup/oshal-apps) | Find existing tools and comparable applications before writing another one. |
| [hello-oshal](https://github.com/emeraldcoastsystemsgroup/oshal-apps/tree/main/hello-oshal) | Inspect a small package with a manifest, browser surface, routes and tests. |
| [NATIVE-APPLICATIONS.md](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/main/NATIVE-APPLICATIONS.md) | Native package contract, route factories, identity/data/network boundaries and a public-only install/reload walkthrough. |
| [BUILDING-EXTENSIONS.md](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/main/BUILDING-EXTENSIONS.md) | Historical source-runtime reference and the maintained engine-container rules, under explicit labels. |
| [SCHEMAS.md](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/main/SCHEMAS.md) | The catalog's schema documentation. |
| [CONTRIBUTING.md](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/main/CONTRIBUTING.md) | Current contribution and validation requirements for that repository. |

Some historical examples refer to a core checkout or a core CLI. Those commands
are not prerequisites supplied by this distribution. Start with the public package
files and your installed server's loader; report a contract you cannot exercise
using those public resources through [support](../support.md).

## Inspect a working example

Clone the public catalog:

```sh
git clone https://github.com/emeraldcoastsystemsgroup/oshal-apps.git
cd oshal-apps
```

Read `hello-oshal/oshal-app.yaml`, its route modules, its README and tests before
copying it. Use a version compatible with your server. The current main branch
can be ahead of the catalog snapshot your installation uses.

A typical package groups its files like this; the exact declarations belong in
its manifest:

```text
my-application/
  oshal-app.yaml
  README.md
  routes/
  tools/
  ui/
  tests/
```

Add persona, storage migration or engine files only when the package needs them.
Keep declared resources inside the package. Follow the example's dependency
declarations rather than importing private platform code into your package.

## Define the contract before adding features

Write down what the package does, the data it keeps, who may use it, the services
it connects to and how a person verifies a successful result. Declare required
applications and exported tools in the manifest. Declare optional partners as
optional. See [application dependencies](../reference/application-dependencies.md).

Use the platform's connection and identity contracts. Network access is governed
by [package egress](../architecture/package-egress.md); adding a URL to interface
code is not a connection declaration. Authenticated routes and caller-owned data
need explicit coverage in the package's tests.

## Validate against the server you intend to support

The distribution includes [test-native-package-release.py](../../scripts/test-native-package-release.py),
a public-only Linux acceptance test requiring Docker Compose, Git and Python 3.
Run it from a distribution checkout with `python3 scripts/test-native-package-release.py`.
It creates an isolated server and example catalog, exercises confirmation,
installation, the actual sandboxed page/API, authentication and reload, then
removes its own containers and volumes. Its nonsecret JSON receipt records the
server and catalog identities. Read the [November 30 result](../release-validation-2026-11-30.md)
for the exact tested scope.

Run the package's documented tests and the catalog's required contribution checks.
Use a separate test installation and disposable data for installation, upgrade,
access and removal checks. Install through the loader workflow available on that
server and verify the manual interface before testing assistant-driven actions.

Record the server version, package version and catalog commit used for the result.
A local route test, a registered Test Lab scenario and a successful installed
workflow establish different things. Describe which one you actually ran.

## Write the package README for its next user

Include these sections with concrete steps:

- Purpose and an example task the package completes.
- Server/capability, connection and resource requirements.
- Installation and the roles to assign.
- First-use setup and a small verifiable workflow.
- Where data is saved, exported and removed.
- Test commands, known limitations and troubleshooting.

Keep public documentation usable without internal design records, private checkout
paths or operator credentials. State what is available in the released package
and label work that still requires a newer runtime.

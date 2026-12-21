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
| [Public native catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) | Find existing tools and comparable applications before writing another one. |
| [`hello-oshal`](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/main/hello-oshal) | Inspect a small package with a manifest, browser surface, routes and tests. |
| [Native application authoring guide](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/main/NATIVE-APPLICATIONS.md) | Read the full native package guide and follow its working example. |
| [BUILDING-EXTENSIONS.md](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/main/BUILDING-EXTENSIONS.md) | Historical source-runtime reference and the maintained engine-container rules, under explicit labels. |
| [SCHEMAS.md](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/main/SCHEMAS.md) | The catalog's schema documentation. |
| [CONTRIBUTING.md](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/main/CONTRIBUTING.md) | Current contribution and validation requirements for that repository. |

Some historical examples refer to a core checkout or a core CLI. Those commands
are not prerequisites supplied by this distribution. Start with the public package
files and your installed server's loader; report a contract you cannot exercise
using those public resources through [support](../support.md).

## Inspect a working example

Clone the public catalog:

```sh
git clone https://github.com/emeraldcoastsystemsgroup/oswarm-apps.git
cd oswarm-apps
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

## Mount your catalog in the disposable installation

After giving the copied package its own identity, commit it in your nonsecret
HTTPS-origin checkout and prepare the source capture described in the native
guide. In your separate test installation directory, create
`compose.author.yaml` using the absolute path to that checkout:

```yaml
services:
  kernel:
    volumes:
      - type: bind
        source: /absolute/path/to/your-catalog
        target: /opt/oshal/private-applications
        read_only: true
        bind:
          create_host_path: false
```

Make the catalog directories traversable and its nonsecret files readable by
container uid 10001. Then recreate the kernel in that test installation:

```sh
docker compose -f compose.yaml -f compose.author.yaml up -d kernel
```

Keep the same override in subsequent commands for this test project. In App
Loader, inspect and confirm its available source, preview your unique package's
artifact and permission radius, then confirm installation. Grant its current
roles and open the declared page. For a committed update, refresh the capture,
review a new preview and use the loader's reload/update workflow. The default
public catalog remains staged separately; a unique package name avoids its
same-name precedence. The reproducible test below performs this full sequence.

## Define the contract before adding features

Write down what the package does, the data it keeps, who may use it, the services
it connects to and how a person verifies a successful result. Declare required
applications and exported tools in the manifest. Declare optional partners as
optional. See [application dependencies](../reference/application-dependencies.md).

Use the platform's connection and identity contracts. Network access is governed
by [package egress](../architecture/package-egress.md); adding a URL to interface
code is not a connection declaration. When a package stores per-person or concurrent
records in PostgreSQL, follow the [relational package store contract](relational-package-store.md):
declare `native: relational` migrations with `scope_key text NOT NULL` and
`scope_key`-led primary, unique and foreign keys under Forced RLS, decompose JSONB
arrays into typed tables with anti-duplication unique indexes, bound SQL `SELECT`
queries with explicit `LIMIT` caps, refuse caller-override scope headers before
database reads, and serve formula-safe CSV, credential-scrubbed JSON and Markdown
exports with `Cache-Control: private, no-store` and `X-Content-Type-Options: nosniff`.
Authenticated routes and caller-owned data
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

# oswarm documentation

Everything here describes what the kernel does today. Technical identifiers keep the kernel's
`oshal` prefix; the product is oswarm.

## Start with your task

| Task | Guide |
| --- | --- |
| See the product and practical example workflows | [Product guide](product.md) |
| Distinguish repositories, release pins and newer catalog work | [Releases and compatibility](releases-and-compatibility.md) |
| Understand private source, public application exports and release promotion | [Git and catalog strategy](git-and-catalog-strategy.md) |
| Understand how the product fits together | [Overview](overview.md) |
| Understand the native kernel, execution, data and deployment | [Architecture and kernel manual](architecture/README.md) |
| Follow a request, edit, installation or publication visually | [Process library](processes/README.md), [diagram gallery](../diagrams/README.md) |
| Go from installation to a first working app | [Getting started](getting-started.md) |
| Choose packages, install them and assign access | [Using applications](applications/using-applications.md) |
| Compare application purposes, requirements and versions | [Application product pages](applications/catalog/README.md) |
| Read tested public release results | [November 30 validation](release-validation-2026-11-30.md) |
| Connect a computer and browser | [Orbit setup](orbit.md) |
| Start developing a public package | [Application authoring](applications/authoring.md) |
| Read status/logs and manage a server | [Everyday operations](operations/everyday.md) |
| Diagnose a failed step | [Troubleshooting](troubleshooting.md) |
| Check licensing, providers and version questions | [FAQ](faq.md) |
| Report a reproducible problem | [Support](support.md) |

The server, Orbit and application catalog have separate versions. Check a guide's
release scope and your installed versions before following a newer package's setup.

## Install and configure

- [installation.md](installation.md): the one-command install on Linux, macOS and Windows; Compose by hand; Kubernetes;
  published image verification; troubleshooting.
- [configuration.md](configuration.md): every environment variable the kernel reads.
- [../install/kubernetes/README.md](../install/kubernetes/README.md): the cluster procedure.
- [../terraform/README.md](../terraform/README.md): the same installation on an existing cluster with Terraform.

## Architecture

Start with the [native kernel guide](architecture/native-kernel.md), then
[execution](architecture/execution.md), [authority and data](architecture/security-and-data.md),
[application boundaries](architecture/application-contract.md) and
[operations](architecture/operating-model.md). The [visual process library](processes/README.md)
pairs diagrams with steps, failure paths and related reading.

- [architecture/README.md](architecture/README.md): index.
- [architecture/connector-http-services.md](architecture/connector-http-services.md): how a
  connector reaches an HTTP service and what it may be configured with.
- [architecture/package-egress.md](architecture/package-egress.md): the network boundary around
  a package.
- [architecture/jarvis-conversation-policy.md](architecture/jarvis-conversation-policy.md): how
  the assistant decides what to do with a turn.
- [architecture/concierge-document-handoff.md](architecture/concierge-document-handoff.md):
  how a conversation hands a document to an application.

## Applications

- [applications/README.md](applications/README.md): the application contracts.
- [applications/relational-package-store.md](applications/relational-package-store.md):
  per-package relational PostgreSQL schemas (`native: relational`), Forced RLS on `scope_key`,
  `pool.relational` transactions and async queues.
- [applications/package-anonymous-routes.md](applications/package-anonymous-routes.md):
  routes a package may serve without a signed-in person.
- [applications/motion-native-integrations.md](applications/motion-native-integrations.md):
  the media and motion integrations a package may declare.
- [reference/application-dependencies.md](reference/application-dependencies.md): how one
  application depends on another.

## Operations

- [operations/README.md](operations/README.md): index.
- [operations/backup-and-restore.md](operations/backup-and-restore.md): backup, restore and
  rollback.
- [operations/oidc.md](operations/oidc.md): sign-in with an identity provider.
- [operations/runtime-logging.md](operations/runtime-logging.md): the logs API and screen.
- [operations/authenticated-metrics.md](operations/authenticated-metrics.md): Prometheus
  scraping.
- [operations/kubernetes-connector.md](operations/kubernetes-connector.md): the Kubernetes
  connector and its RBAC.
- [operations/worker-nodes.md](operations/worker-nodes.md): enrolling worker nodes.
- [operations/test-lab.md](operations/test-lab.md): the test lab.

## Security

- [security/sandbox.md](security/sandbox.md): the container and Bubblewrap sandbox policy,
  local model endpoints, imported files.
- [../SECURITY.md](../SECURITY.md): reporting a vulnerability.

## Reference

- [reference/kernel-api.md](reference/kernel-api.md): native public API entry points
  by product area, with current authority and release boundaries.

- [reference/feature-catalog.md](reference/feature-catalog.md): what the kernel ships, by area.
- [reference/conformance.md](reference/conformance.md): requirement-to-test matrix.
- [reference/deviations.md](reference/deviations.md): where the object model deviates and why.
- [reference/account-backed-inference.md](reference/account-backed-inference.md): inference
  through an account-backed runtime.
- [reference/cli-account-transfer.md](reference/cli-account-transfer.md): moving a CLI account
  into an installation.

## UX

- [ux/README.md](ux/README.md): index.
- [ux/screen-standard.md](ux/screen-standard.md): the screen design standard.
- [ux/experience-observations.md](ux/experience-observations.md): the experience endpoint
  contract.

## Maintaining the documentation

Follow the [documentation standard](maintaining-documentation.md) for as-built
claims, graphics, related-document updates, privacy and verification.

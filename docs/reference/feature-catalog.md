# Native kernel feature map

The kernel supplies the shared workspace foundation; applications supply domain
workflows. This map links capabilities to explanations, operating procedures and
their public contracts. It is a feature inventory, not certification of every
provider, application or computer integration.

![Applications, specialists and connected computers share admitted execution and persistent data.](../assets/workspace-at-a-glance.svg)

## The product foundations

| Area | What the product provides | Read next |
| --- | --- | --- |
| Workspace and applications | A browser workspace for installed screens, application records, tools and specialists. | [Product guide](../product.md), [native architecture](../architecture/native-kernel.md) |
| Identity and access | Sign-in, current application admission, declared roles and operation-specific confirmation. | [Authority and data](../architecture/security-and-data.md), [OIDC](../operations/oidc.md) |
| Jarvis and specialists | Workspace conversation and eligible application-owned answers under the person's authority. | [Conversation flow](../processes/conversation-routing.md), [routing policy](../architecture/jarvis-conversation-policy.md) |
| Durable workflows | Registered definitions, owned tickets, phases, approval pauses and recorded outcomes. | [Execution](../architecture/execution.md), [workflow flow](../processes/workflow-execution.md) |
| Shared workspace services | Workflow Studio authoring/import, personal jobs, scoped knowledge and personal memory, settings, budgets, voice and notification controls. | [Shared services](../architecture/workspace-services.md), [API navigator](kernel-api.md) |
| Package management | Manifest loading, dependency planning, application access and replacement/reload checks. | [Package contract](../architecture/application-contract.md), [dependency reference](application-dependencies.md) |
| Data and files | Scoped records, application namespaces, declared migrations and persistent files. | [Data boundaries](../architecture/security-and-data.md), [recovery](../operations/backup-and-restore.md) |
| Model connections | Configured inference providers and model selection for admitted work. | [Configuration](../configuration.md), [account-backed inference](account-backed-inference.md) |
| Connected services | Bound original-person connections and named confirmed Actions; governed package egress. | [Service sequence](../processes/governed-service-action.md), [egress](../architecture/package-egress.md) |
| Connected computers | Orbit enrollment, computer permissions and supported browser/desktop integration paths. | [Orbit](../orbit.md), [computer flow](../processes/orbit-control.md) |
| Worker execution | Enrolled workers with separately configured and verified executors. | [Worker nodes](../operations/worker-nodes.md) |
| Editable document handoff | Save/read/edit/refresh for participating application editors, with conflict handling. | [Round trip](../processes/document-round-trip.md), [adapter coverage](../architecture/concierge-document-handoff.md) |
| Operations and observation | Runtime logs, authenticated metrics, diagnostic surfaces and recovery procedures. | [Operating model](../architecture/operating-model.md), [operations](../operations/README.md) |
| Application authoring | Public package examples, declarations, scoped data/tools and install/reload validation. | [Authoring](../applications/authoring.md), [application contracts](../applications/README.md) |
| Application publication | Reviewed exports, independent catalog history, private owner review and explicit release promotion. | [Publication flow](../processes/catalog-publication.md), [Git strategy](../git-and-catalog-strategy.md) |

## Understand the boundaries

An installed package, a declared bot, a connected node and a completed operation
are different facts. A workflow needs its actual executor; a service needs the
intended person's connection; a document edit needs its participating adapter;
a computer action needs a supported bridge and permission. The guides identify
these boundaries and the actual result to inspect.

Package manifests declare dependencies and named/composite roles through the
existing authorization path. Current readiness and admitted metadata matter;
the [experience observation contract](../ux/experience-observations.md) requires
visible unavailability when an observation cannot be supplied. Declarations do
not establish successful execution.

## Versions and evidence

Use [release compatibility](../releases-and-compatibility.md) for the published
image, selected catalog and Orbit identities. [Release acceptance](../release-validation-2026-11-30.md)
records the actual tested combination and limits. [Conformance](conformance.md)
and [deviations](deviations.md) retain their detailed requirement/object-model
scope; they do not turn the entire feature inventory into installed acceptance.

This map deliberately carries no manually maintained totals for crates, bots,
applications or providers. The package [catalog matrix](../applications/catalog/README.md)
is tied to its named reviewed snapshot. Follow the [documentation standard](../maintaining-documentation.md)
when capabilities or related collateral change.

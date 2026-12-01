# Architecture and kernel manual

The native kernel supplies the shared workspace foundation. Applications supply
domain workflows, specialists and editable work. These guides explain both without
requiring access to private implementation source.

![Applications, Jarvis and Orbit share the native kernel's identity, execution and persistent state.](../assets/workspace-at-a-glance.svg)

## Read the system as a whole

| Guide | What you will understand |
| --- | --- |
| [Native kernel and deployment](native-kernel.md) | Product responsibilities, integration boundaries and published Compose topology. |
| [How work executes](execution.md) | Conversations, application handoffs, durable workflows and actual outcomes. |
| [Authority, data and connections](security-and-data.md) | Identity, roles, confirmation, namespaces, secrets and outbound work. |
| [Kernel and application contract](application-contract.md) | Package declarations, dependencies, personal access, reload and retained data. |
| [Operating model](operating-model.md) | Readiness, versions, recovery, updates and release promotion. |
| [Shared workspace services](workspace-services.md) | Workflow Studio, jobs, knowledge, personal memory, settings, budgets, voice and notifications. |
| [API navigator](../reference/kernel-api.md) | Public entry points and links to each area's authority and operating contract. |
| [Visual process library](../processes/README.md) | User journeys with success, refusal and recovery paths. |

The public [`oshal` kernel documentation](https://github.com/emeraldcoastsystemsgroup/oshal/tree/main/docs/kernel)
also contains these reviewed guides and graphics. Older source and architecture
material there retains its historical context. Kernel documentation is public;
maintained native kernel source remains private.

## Detailed public contracts

Start with [the product overview](../overview.md) for the server, applications,
provider, storage and Orbit responsibilities. The references below go deeper into
particular public contracts; installing the distribution requires no kernel source.

| Document | What it answers |
| --- | --- |
| [jarvis-conversation-policy.md](./jarvis-conversation-policy.md) | When the assistant answers in the conversation, hands a request to an application's bot, or queues a ticket. |
| [connector-http-services.md](./connector-http-services.md) | How reviewed connector resources execute through native original-person Actions. |
| [package-egress.md](./package-egress.md) | How a sandboxed application reaches the network: declared hosts, kernel-held connector credentials, the fenced transport. |
| [concierge-document-handoff.md](./concierge-document-handoff.md) | How an application's visible document is saved, read and edited by the embedded concierge or Jarvis, and refreshed on return. |

Related: [feature map](../reference/feature-catalog.md), [diagram gallery](../../diagrams/README.md),
[documentation standard](../maintaining-documentation.md), [release compatibility](../releases-and-compatibility.md).

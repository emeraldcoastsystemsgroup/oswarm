# Native kernel API navigator

Use this map to find the public interface for a product area. It describes
maintained native routes, with `{id}` and `{name}` representing actual resource
identifiers. Your installed image determines which contracts are available.
This is a curated navigator, not an exhaustive schema or a blanket permission
grant. Use the application UI and its actual request/response requirements.

## Identity and admission

Requests use the intended person's admitted session or supported token. Current
authority is checked by the operation; reading a page or finding a route does not
grant permission to mutate its records. An operation requiring confirmation also
needs a fresh token from `POST /confirmations`. The selected connected-service
Action contract carries it as `X-Oshal-Confirm`. Do not put bearer credentials in
URLs, documentation examples or support logs.

Read [authority/data](../architecture/security-and-data.md) and the relevant
contract for account binding, argument schemas, ownership and confirmation.

## Entry points by task

| Area | Representative method and path | What to use it for | Explanation |
| --- | --- | --- | --- |
| Version | `GET /version` | Identify the running binary. | [Operating model](../architecture/operating-model.md) |
| Health/readiness | `GET /health`, `GET /readyz` | Inspect the server's respective probes. | [Everyday operations](../operations/everyday.md) |
| Inventory | `GET /inventory` | Inspect admitted runtime inventory. | [Feature map](feature-catalog.md) |
| Confirmation | `POST /confirmations` | Obtain a fresh operation confirmation. | [Service action](../processes/governed-service-action.md) |
| Tickets | `GET /tickets`, `POST /tickets` | Inspect eligible work or create a ticket. | [Execution](../architecture/execution.md) |
| Ticket history and run | `GET /tickets/{id}/history`, `GET /tickets/{id}/run` | Inspect actual transitions and run provenance. | [Workflow process](../processes/workflow-execution.md) |
| Workflow projection | `GET /tickets/{id}/workflow` | Inspect the run's workflow structure. | [Execution](../architecture/execution.md) |
| Approval/cancellation | `POST /tickets/{id}/approve`, `POST /tickets/{id}/cancel` | Perform an admitted confirmed transition. | [Execution](../architecture/execution.md) |
| Guidance/children | `POST /tickets/{id}/guidance`, `POST /tickets/{id}/children` | Supply guidance or create eligible child work. | [Execution](../architecture/execution.md) |
| Personal application access | `GET /api/authorization/me` | Inspect the person's effective application access. | [Application contract](../architecture/application-contract.md) |
| Composite access | `GET /api/authorization/composites`, `POST /api/authorization/composites/preview`, `POST /api/authorization/composites/apply` | Inspect, preview and apply the declared role plan with required authority. | [Dependency/access reference](application-dependencies.md) |
| Package reload | `POST /api/packages/reload` | Request an administrative dependency-ordered reload. | [Package lifecycle](../processes/package-lifecycle.md) |
| Application concierge | `POST /api/swarm/bots/{selector}/ask` | Ask an eligible declared bot. | [Conversation policy](../architecture/jarvis-conversation-policy.md) |
| Connector actions | `POST /connectors/{id}/actions/{operation}` | Execute the named bound service operation with confirmation. | [Connector contract](../architecture/connector-http-services.md) |
| Computer inventory | `GET /api/computers` | Inspect the person's eligible connected computers. | [Orbit flow](../processes/orbit-control.md) |
| Node profile | `GET /nodes/{id}/profile` | Read the admitted node's profile. | [Orbit](../orbit.md), [workers](../operations/worker-nodes.md) |
| Personal schedules | `GET /api/v1/schedules`, `POST /api/v1/schedules` | Inspect or create eligible personal work. | [Shared services](../architecture/workspace-services.md) |
| Studio definitions | `GET /api/workflow-studio/definitions`, `POST /api/workflow-studio/definitions` | Inspect or create owned workflow drafts. | [Shared services](../architecture/workspace-services.md) |
| Studio validation/publication | `POST /api/workflow-studio/definitions/{id}/validate`, `POST /api/workflow-studio/definitions/{id}/publish` | Validate and publish an eligible definition. | [Shared services](../architecture/workspace-services.md) |
| Studio assistance/import | `POST /api/workflow-studio/assist`, `POST /api/workflow-studio/import/n8n` | Obtain reviewable authoring help or a sanitized native outline. | [Shared services](../architecture/workspace-services.md) |
| Knowledge | `GET /knowledge/{collection}`, `POST /knowledge/{collection}` | Retrieve or ingest documents within admitted scope. | [Knowledge and memory](../architecture/workspace-services.md#knowledge-and-personal-memory) |
| Personal memory | `GET /api/memory`, `GET /api/memory/export`, `DELETE /api/memory` | Inspect, export or delete the person's held memory. | [Personal memory boundary](../architecture/workspace-services.md#knowledge-and-personal-memory) |
| Settings | `GET /settings/{key}`, `PUT /settings/{key}` | Read or change admitted settings. | [Configuration](../configuration.md) |
| Budgets | `GET /api/budgets` | Read the person's budget/spend view. | [Shared services](../architecture/workspace-services.md) |
| Notification preferences | `GET /api/notify/prefs`, `POST /api/notify/prefs` | Read or save the person's channel/topic preferences. | [Shared services](../architecture/workspace-services.md) |
| Voice | `GET /api/voice/providers`, `POST /api/voice/synthesize`, `POST /api/voice/transcribe` | Inspect providers or request the admitted audio operation. | [Shared services](../architecture/workspace-services.md) |
| Logs | `GET /api/v1/logs/query` | Read bounded admitted diagnostic output. | [Logging contract](../operations/runtime-logging.md) |
| Metrics | `GET /metrics` | Scrape with the required metrics authorization. | [Authenticated metrics](../operations/authenticated-metrics.md) |
| Backup/restore | `POST /admin/backup`, `POST /admin/restore` | Use the administrative archive lifecycle with its required authority/confirmation. | [Backup and restore](../operations/backup-and-restore.md) |

## Interpret outcomes honestly

Treat refusals, validation messages and partial results as part of the contract.
Do not infer application readiness from a health probe, external delivery from a
saved preference or a complete provider inventory from a page of results. A remote
write timeout can be uncertain; read the original record before retrying.

The former source-runtime route set and its anonymous cockpit assumptions are
historical. Follow the native workspace's current sign-in and admission behavior.
Record the running image and relevant catalog/application/Orbit versions when
reporting a mismatch. [Published acceptance](../release-validation-2026-11-30.md)
states what was exercised against named public artifacts; this map does not claim
every listed route passed a new installed acceptance run.

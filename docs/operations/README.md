# Operations

Start with the [operating model](../architecture/operating-model.md) for readiness,
persistence, recovery and version boundaries. The [first-application flow](../processes/first-working-application.md)
connects setup to a useful result; [publication](../processes/catalog-publication.md)
explains the separate catalog lifecycle.

| Document | What it answers |
| --- | --- |
| [everyday.md](./everyday.md) | Status, logs, start/stop/restart, configuration, update preparation and retained data. |
| [authenticated-metrics.md](./authenticated-metrics.md) | How operators read the kernel's authenticated metrics. |
| [backup-and-restore.md](./backup-and-restore.md) | Administrative endpoints, the backup and restore procedures and schema contract provenance for `oshald`. |
| [kubernetes-connector.md](./kubernetes-connector.md) | Selected cluster trust, namespace RBAC, original-person connections and bounded exec. |
| [oidc.md](./oidc.md) | OIDC signing-key declarations, the registered redirect URI, who may sign up, and how browser sessions last and end. |
| [runtime-logging.md](./runtime-logging.md) | The Logs screen, diagnostic levels, what the recent buffer retains and the log API routes. |
| [test-lab.md](./test-lab.md) | Native Test Lab execution: the pinned runtime image, the isolated container and what a passed result requires. |
| [worker-nodes.md](./worker-nodes.md) | Provisioning a pinned named-CLI worker image and enrolling one Bubblewrap-isolated `oshal-node` worker. |

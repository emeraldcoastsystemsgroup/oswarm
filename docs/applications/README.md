# Applications

See the [kernel/application boundary](../architecture/application-contract.md),
[installation and reload flow](../processes/package-lifecycle.md) and
[manual/assistant document round trip](../processes/document-round-trip.md)
for the architecture behind the application experience.

For people installing and using applications:

- [Application product pages](catalog/README.md): purpose, first workflows,
  prerequisites, access, data and version boundaries for every reviewed public package.

- [Product workflows](../product.md): what the applications are for and where to start.
- [Published components and compatibility](../releases-and-compatibility.md): the
  default catalog, newer snapshots and legacy guidance.

- [Choose, install and use applications](using-applications.md): catalog revisions,
  dependencies, access, connections, updates and desktop integration boundaries.
- [Public native application catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps):
  browse packages by suite and read each package's README and manifest.
- [Start authoring an application](authoring.md): public examples, contracts,
  validation and what a package README should explain.

## Contract reference

Per-application contracts the kernel enforces for store packages. Application code lives in
the store repositories; these pages say what a manifest may declare and what the kernel does
with it.

| Page | What it covers |
| --- | --- |
| [relational-package-store.md](./relational-package-store.md) | Dedicated `pkg_<name>` PostgreSQL schemas (`native: relational`), `NOBYPASSRLS` runtime roles, `scope_key`-led keys under Forced RLS, transactional `pool.relational` calls, async `FOR UPDATE SKIP LOCKED` queues and anti-replication requisition tombstones. |
| [package-anonymous-routes.md](./package-anonymous-routes.md) | Exact GET/HEAD reads served without a sign-in, and the kernel-held link registry that scopes them to the person who published the link. |
| [motion-native-integrations.md](./motion-native-integrations.md) | Original-owner engine runs, the native artifact exchange, typed Motion transfer and render profiles, and the Video consumer. |
| [../reference/application-dependencies.md](../reference/application-dependencies.md) | Dependencies, composite roles, and the `extends` add-on data namespace. |

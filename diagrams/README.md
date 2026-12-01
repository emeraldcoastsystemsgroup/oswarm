# Architecture and process diagrams

Read these graphics directly on GitHub, open the related guide for the explanation,
or use the offline viewers for pan, zoom, themes, source copying and SVG export.
Download/clone this folder and open `index.html` with its companion files. GitHub
shows HTML source rather than running the interactive viewer.

| Diagram | Explanation | Editable source | Interactive viewer |
| --- | --- | --- | --- |
| [Workspace architecture](workspace-architecture.svg) | [Read the guide](../docs/architecture/native-kernel.md) | [Mermaid](workspace-architecture.mmd) | [Offline HTML](workspace-architecture.html) |
| [Deployment and persistence](deployment-boundaries.svg) | [Read the guide](../docs/architecture/native-kernel.md#deployment-without-a-source-checkout) | [Mermaid](deployment-boundaries.mmd) | [Offline HTML](deployment-boundaries.html) |
| [From installation to a useful result](first-working-application.svg) | [Read the guide](../docs/processes/first-working-application.md) | [Mermaid](first-working-application.mmd) | [Offline HTML](first-working-application.html) |
| [Connected computer permissions](orbit-control.svg) | [Read the guide](../docs/processes/orbit-control.md) | [Mermaid](orbit-control.mmd) | [Offline HTML](orbit-control.html) |
| [Private source to reviewed application catalog](catalog-publication.svg) | [Read the guide](../docs/processes/catalog-publication.md) | [Mermaid](catalog-publication.mmd) | [Offline HTML](catalog-publication.html) |
| [A durable workflow run](workflow-execution.svg) | [Read the guide](../docs/processes/workflow-execution.md) | [Mermaid](workflow-execution.mmd) | [Offline HTML](workflow-execution.html) |
| [Manual work and assistant editing](document-round-trip.svg) | [Read the guide](../docs/processes/document-round-trip.md) | [Mermaid](document-round-trip.mmd) | [Offline HTML](document-round-trip.html) |
| [A connected service action](governed-service-action.svg) | [Read the guide](../docs/processes/governed-service-action.md) | [Mermaid](governed-service-action.mmd) | [Offline HTML](governed-service-action.html) |
| [Application installation and reload](package-lifecycle.svg) | [Read the guide](../docs/processes/package-lifecycle.md) | [Mermaid](package-lifecycle.mmd) | [Offline HTML](package-lifecycle.html) |
| [Conversation and background work](conversation-routing.svg) | [Read the guide](../docs/processes/conversation-routing.md) | [Mermaid](conversation-routing.mmd) | [Offline HTML](conversation-routing.html) |

## Product architecture

![Workspace architecture and external boundaries.](workspace-architecture.svg)

The [kernel manual](../docs/architecture/README.md) explains responsibilities,
execution, authority/data, package contracts and operation. The
[process library](../docs/processes/README.md) explains triggers, steps, refusal
paths, results and related procedures.

## Sources, accessibility and updates

The `.mmd` file is each diagram's editable source. The `.svg` is a portable image
with text labels and no external assets or HTML labels; `.html` is the offline
viewer. Process pages also carry an expandable matching Mermaid version. Dashed
boxes in the architecture identify external components. Diagrams show logical
responsibilities unless their guide explicitly identifies a deployment posture.

Update sources, embedded copies and renders together. Verify syntax, offline
rendering, both themes, fit and export; inspect labels at normal reading size.
Follow the [documentation standard](../docs/maintaining-documentation.md).
The bundled `mermaid.min.js` renders diagrams offline; it retains upstream's
[MIT licence](MERMAID-LICENSE.txt). Product docs and original diagrams use this
repository's [licence](../LICENSE). The rendering dependency does not relicense
the server image.

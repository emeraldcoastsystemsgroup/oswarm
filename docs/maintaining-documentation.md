# Documentation standard and maintenance

Documentation is a product surface. A reader should understand what the product
does, why it is useful, what setup it needs and how to inspect its result without
reading implementation code or finding an old conversation. These rules carry
forward the existing as-built and anti-drift standards.

## Describe the behavior that exists

- Explain purpose and a concrete useful outcome before internals. Name the reader
  and prerequisites when they are not obvious.
- Describe implemented behavior accurately in both directions. Keep plans in
  explicitly labelled planning material; do not hide shipped features as future work.
- Distinguish declarations, source tests, installed acceptance and actual external
  provider/device acceptance. State the relevant version boundary.
- Do not invent competitive absolutes or quantitative claims. Performance and
  financial figures require a traceable source and measurement posture.
- Generate inventories from the reviewed tree. Do not hand-type moving app, bot,
  connector, crate or provider totals into evergreen prose.

## Build a usable reading path

Every important product surface needs an entry point. A feature guide covers its
purpose, first workflow, requirements, access, saved result, failure recovery and
related reading. Tool-backed assistants need reachable setup instructions. Link
new pages from their topic index and the main documentation index; detailed
material belongs in topic folders.

Architecture guides identify responsibilities, deployment/trust boundaries, data
ownership and external dependencies. Process guides explain the trigger, steps,
approvals/refusals, result and recovery. A large graphic without those descriptions
is not a complete guide.

Use concise highlights, comparison tables and graphics to improve understanding.
Prefer editable vectors for architecture and processes. Supply useful alt text,
contrast, readable labels and explanatory captions. Never use screenshots with
private records or credentials. Label concept diagrams; they are not screenshots.

## Keep visuals and related documents current

The [gallery](../diagrams/README.md) holds editable sources. When a flow changes,
update its `.mmd`, rendered `.svg`, offline `.html` and embedded Mermaid together.
Check syntax in a real renderer, verify offline operation and inspect at normal
reading size. Fit, theme, source and export controls must work.

When behavior changes, reconcile its product entry point, setup/operation guide,
contract, process graphic, feature map and relevant release/planning collateral
in the same delivery. Identify unaffected items during review. Dated evidence
retains original artifact identities and coverage. Internal plans and operational
evidence remain outside public exports.

This distribution maintains the public master kernel chapters. Public
`oshal/docs/kernel` carries their reviewed mirror and vector graphics, with links
rewritten for that repository. Update both in the same delivery. Its
`MAINTENANCE.md` records mappings and the historical/current boundary. Never
bulk-copy private kernel documentation.

## Verify before delivery

1. Ground claims in current contracts, templates and implementation where needed;
   review the resulting material for public suitability.
2. Check relative links, anchors, related guides, pinned references, diagram-source
   parity and vector safety.
3. Render changed graphics, inspect layout and exercise offline controls.
4. Review the exact diff and run the unchanged publication gate. Private machine
   details, credentials and private development history never enter public docs.
5. Land through the normal PR process and verify the public reading path. Report
   documentation checks as documentation checks, not product acceptance.

Run the dependency-free documentation check locally with Python 3:

```sh
python scripts/check-documentation.py
# With a sibling checkout of the public oshal documentation:
python scripts/check-documentation.py --kernel-mirror ../oshal
```

It checks relative targets and heading anchors, source/viewer/embedded diagram
parity, safe source-bound SVGs and, when supplied, the explicit public mirror
mapping. SVG exports retain a hash of their Mermaid source. The browser's offline
viewer can export a portable SVG after changing its source; inspect that result
and verify both themes before committing it. The command does not execute product
workflows or replace the publication gate.

The application publisher is separate: a host job with its own privacy gates.
No paid Actions workflow is needed. See [Git strategy](git-and-catalog-strategy.md)
and [publication flow](processes/catalog-publication.md).

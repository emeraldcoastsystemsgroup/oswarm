# AI Office

Edit PowerPoint slides, Word documents and Excel workbooks in place, with selectable content, typed properties, revision history, real Office exports and a pinned Concierge.

Package `presentations`, version **2.20.23**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/oshal-app.yaml).

## First workflow

1. Open AI Office and create or import a slide deck, document or workbook.
2. Select actual content, change a property and save; reopen it and export the corresponding Office format to inspect the result.

Open **AI Office** (`/api/presentations/editor/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | [Create](create.md) |
| Optional connectors | `dropbox`, `github`, `google-drive`, `google`, `microsoft`, `slack` |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/README.md) for feature-specific requirements.

The manifest declares **128–512 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `test-catalog`, `deck-generation`, `storage`, `application-authorization`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `gmail.googleapis.com`, `graph.microsoft.com`, `slack.com`, `files.slack.com`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/authorization.yaml): `viewer`, `editor`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `documents` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

The package declares 7 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `oshal_presentations`, `office_editor_originals`, `office_editor_original_parts`, `office_editor_documents`, `office_editor_revisions`, `office_editor_requests`, `office_editor_exports`, `office_editor_shares` (see migrations for the rest). It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **2.20.3** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments tracked after the pinned snapshot (through `2.20.31`):** full-screen Slide Presenter Mode with desktop keyboard navigation and phone touch swipe, live speaker notes, next-slide preview, elapsed timer, `?present=1&slide=N` deep link and `office-present-deck` tool (`2.20.26`), worksheet formula-safe CSV export (`2.20.27`), bounded RFC 4180 CSV workbook import (`.csv` / `text/csv`) with formula-trigger neutralization (`2.20.28`), round-trip Markdown (`.md`) Word and PowerPoint export plus reviewed Markdown-to-Word import (`2.20.29`), and expansion of the Excel workbook formula engine to **66 functions** (adding `AVERAGEIFS`, `SUMPRODUCT`, `STDEV.S`, `VAR.S`, `RANK.EQ`, `LARGE`, `SMALL`, `PERCENTILE.INC`, `NETWORKDAYS`, `WORKDAY`, `YEARFRAC`, `SEARCH`, `REPT`, `PROPER` on top of `XLOOKUP`, `IFS`, `SWITCH`, `PMT`, `NPV` and `VLOOKUP`) alongside formula-safe TSV (`.tsv`) workbook export and reviewed TSV import (`2.20.30`), and expansion of the Excel workbook formula engine from 66 to **80 functions** (`XMATCH`, `CHOOSE`, `TEXTBEFORE`, `TEXTAFTER`, `REPLACE`, `EXACT` and more, `2.20.31`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/presentations.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/presentations/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

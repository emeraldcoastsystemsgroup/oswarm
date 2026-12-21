# Little Monsters

SAT and ACT Study Lab with a shared question bank, private answer and timing history, progress dashboard, saved topic training, monster-taught lesson videos and a Jarvis study coach, plus class lectures, flashcards and tutoring.

Package `little-monsters`, version **1.10.1**, suite `ai-home`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/oshal-app.yaml).

## First workflow

1. Open SAT & ACT, choose a topic and complete a short practice set.
2. Review the answer and timing history on the progress dashboard; use Tutor or Flashcards for the topic that needs practice.

Open **SAT & ACT** (`/api/education/test-prep`), **Class dashboard** (`/api/education/dashboard`), **My Day** (`/api/education/my-day`), **Tutor** (`/api/education/tutor`), **Flashcards** (`/api/education/flashcards-hub`), **Games** (`/api/education/arcade`); see the manifest for all 17 declared destinations. Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [AI Office](presentations.md), [Circuit Lab](circuit-lab.md), [Intelligent Communication](email-summarizer.md) |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/README.md) for feature-specific requirements.

The manifest declares **32–128 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `bound-workflow-results`, `application-authorization`, `experience-roles`, `test-catalog`, `deck-generation`, `voice`, `rag`, `tool-registry`, `storage`, `app-dependencies`. A newer capability declaration does not add that capability to an older server image.

Declared network destinations: `openlibrary.org`, `covers.openlibrary.org`, `api.crossref.org`, `doi.org`, `dx.doi.org`, `en.wikipedia.org`, `*.wikipedia.org`, `www.britannica.com`, `www.nationalgeographic.com`, `kids.nationalgeographic.com`, `science.nasa.gov`, `www.nasa.gov`. Read the manifest and setup notes for the connection attached to each destination.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/authorization.yaml): `student`, `teacher`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `learner` (own), `teaching` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `public`. The package declares 23 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `lm_classes`, `lm_students`, `lm_enrollments`, `lm_flashcard_sets`, `lm_flashcards`, `lm_flashcard_progress`, `lm_assignments`, `lm_xp_events` (see migrations for the rest). Declared knowledge collections: `lm-class-*`, `lm-cls-*`, `lm-prv-*`, `lm-shr-*`, `lm-material-*`, `lm-global-*`. It also declares lasting file storage.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.9.2** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.11.0`):** consolidated tenant- and enrollment-scoped assignment analytics (`GET`/`HEAD /api/education/assignments?view=summary` for overdue, due-soon, completed, class, status and type breakdowns) and formula-safe RFC 4180 CSV export (`?format=csv`) with inline pure-DOM My Day filter and export controls (`1.10.5`), credential-free Markdown assignment briefs (`GET`/`HEAD /api/education/assignments/export.md` and `?format=md`) and JSON attachments (`?format=json`), RFC-9110 `405` method guards, keyboard `.skip-link` and Clear/`Escape` filter reset while staying within the 256-entry `authorization.yaml` binding cap (`1.10.6`), 29 canonical caller-override header refusals pre-read across `home-summary` and assignments exports, RFC-9110 `405` + `HEAD` parity on `home-summary`, explicit SQL `LIMIT 500` assignment reads, NBSP/ZWSP/BOM/NUL CSV formula neutralization, PEM/Basic/Slack/AWS/JWT scrubbing, `X-Export-Count`, native `download` attributes, `.skip-link:focus-visible`, `prefers-reduced-motion`, and Clear focus return (`1.10.7`), plus explicit literal `ENABLE` and `FORCE ROW LEVEL SECURITY` and natural anti-duplication unique indexes across all 36 `lm_*` tables alongside the 39-table `native: relational` `pkg_little_monsters` [relational PostgreSQL package store](../relational-package-store.md) schema (71 composite `scope_key`-led foreign keys and `<= 64 KiB` classroom RAG chunks) and `pool.relational` adapter (`1.11.0`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/little-monsters.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/little-monsters/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

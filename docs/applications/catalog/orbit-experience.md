# Orbit

Explore your admitted applications, relationships and recent work in the Orbit map.

Package `orbit-experience`, version **1.1.8**, suite `ai-productivity`. This page describes the [December 17 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/orbit-experience/oshal-app.yaml).

## First workflow

1. Open the Orbit workspace view and inspect your admitted applications and relationships.
2. Open an application or recent item from the map; this workspace view is distinct from installing the Orbit computer companion.

Open **Orbit** (`/api/orbit-experience/app`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | [Smart Home](home.md), [Shopping](purchasing.md), [Finance](finance.md), [Little Monsters](little-monsters.md), [Movies & TV](movies.md), [Spotify](spotify.md), [Travel](travel.md), [AI Office](presentations.md), [Calendar Preparation](calendar.md), [Intelligent Communication](email-summarizer.md), [World Intelligence](world.md), [Switchboard](switchboard.md), [Social](social.md), [Calling Assistant](calling-assistant.md), [Marketing Engine](marketing-engine.md), [Venture Plan](venture-plan.md), [Payroll](payroll.md), [Payments](payments.md), [Identity Hub](identity.md), [CAD Studio](cad-studio.md), [Circuit Lab](circuit-lab.md), [Create](create.md), [Portrait Studio](portrait-studio.md), [Video Studio](video.md), [LoRA Studio](lora.md), [Vids Studio](vids.md), [Creative Studio](creative-studio.md), [Scan to Print](scan-to-print.md), [Brand Graphics](brand-graphics.md), [Motion Studio](motion-studio.md), [Publishing Studio](publishing-studio.md), [PDF Workbench](pdf-workbench.md), [Scene Studio](scene-studio.md), [Storage](storage.md), [Intelligent Career](career-hunter.md), [Dungeon Master](dnd.md), [Game Show](game-show.md), [Games](games.md), `jarvis`, `workflow-studio` |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/orbit-experience/README.md) for feature-specific requirements.

The manifest declares **16–64 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `application-authorization`, `experience`, `experience-roles`, `app-dependencies`, `test-catalog`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/orbit-experience/authorization.yaml): `member`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `application` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

No migrations are declared at this snapshot; that alone does not establish that the app, a member app or its external provider retains no data.

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

The default installer catalog contains **1.1.8** of this package. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

**Newer server shipments queued for the next public catalog cut (through `1.1.11`):** fail-closed `authorizeExperienceAccess` enforcement, tightened activation context validation, and `X-Content-Type-Options: nosniff` alongside `Cache-Control: private, no-store` on Orbit `GET`/`HEAD` asset responses (`1.1.9`); catalog-bound fail-closed readiness root (`GET`/`HEAD /`), strict allowlisted query validation (`400`), RFC-9110 `405` (`Allow: GET, HEAD`) and `HEAD` `Content-Length` parity, `<= 256` `bindings.http` across all 40 members, and pure-DOM skip-link, `:focus-visible`, modal scroll containment, and `Escape` focus-restore accessibility (`1.1.10`); plus 30-header case-insensitive pre-read `403 caller_override_refused`, PEM/token credential redaction, `private, no-store`/`nosniff` on `/_smoke`, and `Escape`-to-clear directory search with focus retention (`1.1.11`). These releases are not yet in the December 17 `38f5f025` snapshot pinned above; see [repositories and compatibility](../../releases-and-compatibility.md).

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/orbit-experience/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/38f5f0251180da1bc98f5ece3fa12043e931c40e/orbit-experience/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/audits/orbit-experience.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/orbit-experience/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/blob/38f5f0251180da1bc98f5ece3fa12043e931c40e/orbit-experience/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

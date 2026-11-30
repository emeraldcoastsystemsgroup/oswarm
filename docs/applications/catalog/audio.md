# Audio Studio

Multitrack audio workstation, stem isolation, DSP effects, dynamic mixing, and mastering with Jarvis and concierge voice assistant.

Package `audio`, version **1.2.4**, suite `ai-creative`. This page describes the [November 30 catalog snapshot](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/oshal-app.yaml).

## First workflow

1. Create a short multitrack project and import owned audio.
2. Adjust an effect or mix setting, save and reopen the project, then listen to the exported result.

Open **Audio Studio** (`/api/audio/ui`), **Audio Editor** (`/api/audio/editor/ui`). Paths are relative to your own server and still require its normal access checks.

## Setup and prerequisites

Install through App Loader, review the source and readiness result, and assign access before opening the app.

| Requirement | Declaration at this snapshot |
| --- | --- |
| Required applications | None declared |
| Required connectors | None declared |
| Required tools | None declared |
| Optional applications | None declared |
| Optional connectors | None declared |

An optional connection can be essential to a particular feature even when the package itself installs without it. Configure the connection for the person doing the work; check the [package setup notes](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/README.md) for feature-specific requirements.

The manifest declares **64–256 MiB** of package memory (declared). This is a package estimate, not measured whole-server capacity or engine qualification.

AI use is itemized in the manifest's `rating.features`; connect the provider required by the operation before requesting it.

Declared server capabilities: `storage`, `app-dependencies`, `test-catalog`, `application-authorization`, `experience-roles`. A newer capability declaration does not add that capability to an older server image.

## Access and data

[Named roles](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/authorization.yaml): `viewer`, `reader`, `producer`, `creator`, `editor`, `exporter`, `admin`. These roles have different grants; choose the role that permits the intended operation rather than inferring write access from a visible page.

The authorization catalog declares `studio` (own), `editor` (own). Inspect its permission and binding tables for the exact scope of a read, change, export or execution.

Manifest scope: `person`. The package declares 2 migration files; review [its manifest](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/oshal-app.yaml) and migration files for saved records. Declared SQL tables include `audio_blobs`, `audio_projects`, `audio_revisions`, `audio_stems`, `audio_mixdowns`, `audio_audit_log`. It also declares lasting file storage. 

Use the app's supported export/delete controls for your records. Before uninstalling, read App Loader's dependency and data impact. Deactivation, uninstall with retained data, destructive data removal and deleting a connected provider's copy are separate operations. Back up work that matters; do not assume uninstall erases remote records.

## Version and verification boundary

This package is **absent from the default installer catalog**. This page can therefore describe features unavailable in a default installation. See the [release evidence](../../release-validation-2026-11-30.md) for the exact tested server/catalog combination.

The package declares [tests/test-lab.yaml](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/tests/test-lab.yaml). Its scenarios and the [tests directory](https://github.com/emeraldcoastsystemsgroup/oshal-apps/tree/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/tests/) describe test scope; their presence is not a passed run. The [public audit record](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audits/audio.json) must be read for its actual status; publication is not workflow certification. This documentation review did not execute this application's provider, engine or full user workflow.

[Full package notes](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/README.md) · [Manifest](https://github.com/emeraldcoastsystemsgroup/oshal-apps/blob/850810a6ea346e57fad8e6b53be8de9c164b53fe/audio/oshal-app.yaml) · [Choose and use applications](../using-applications.md) · [Report a problem](../../support.md)

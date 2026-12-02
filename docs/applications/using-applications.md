# Choose, install and use applications

Start with a working server and AI connection using [the first-run guide](../getting-started.md).
Browse the [public native application catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps).
It groups packages by suite and links to their manifests and setup guides.
Check the catalog commit in App Loader for the version your workspace can install.

## Choose an application for a task

Use the catalog description to find candidates, then read the package's README
and `oshal-app.yaml`. Check these before installing:

| Item | What to establish |
| --- | --- |
| Purpose | The package supports the workflow you want. |
| Version and status | The version at your selected catalog commit is eligible for your installation. |
| Dependencies | Required applications, tools and capabilities are available. |
| Connections | You can supply the external account or provider the workflow needs. |
| Resources | Your machine has room for any additional engine or model. |
| Access | An administrator can assign the application's declared roles to the intended people. |

A catalog entry or a published README does not prove that every feature is ready
on your server. Use App Loader's preview and the actual installation result as
the check for that combination of package, catalog and server version.

## Install through App Loader

1. Sign in with an account allowed to manage applications and open **App Loader**.
2. Confirm the catalog source and selected commit. The installer stages a reviewed
   snapshot; it does not follow every new commit on the catalog's main branch.
3. Select the package and review the dependency and installation preview.
4. Install it and read any refusal or missing requirement shown by the loader.
5. Assign the intended people the application's current roles using application
   access management. Where a composite role is offered, review its component plan.
6. Open the application and complete its connection or first-use setup.

Use the application's manual workflow with a small example before asking its
assistant to make a longer sequence of changes. Check the saved result in the
application, rather than treating a conversational reply as proof it was saved.

## Know which requirement is missing

| Symptom | First check |
| --- | --- |
| Package is absent from the list | Catalog source, commit and whether that snapshot contains the package. |
| Install or activation is refused | The loader's exact dependency, capability or readiness message. |
| Installed but unavailable to a person | Their current application role and any blocked required component. |
| Application opens but a connected operation fails | That person's connection and the package's setup instructions. |
| Manual controls work but the assistant does not answer | The selected AI provider/model and its connection. |
| A desktop window is not controllable | Orbit, that computer's permission and the desktop program's supported bridge. |

The [dependency reference](../reference/application-dependencies.md) explains how
required and optional components differ. Dependency installation and permission
assignment are separate operations.

## Updating and removing packages

Use App Loader's update workflow to select a newer catalog revision and review
its changes. Re-running the server installer preserves a non-empty staged catalog;
it is not a catalog refresh command. Back up valuable application data before a
package change that changes storage or workflows.

Read the loader's removal impact before removing an application. A dependent
application can require it. Removing code, removing access and deleting stored
data are different choices; do not assume one implies another.

Server upgrades and package updates are separate. Keep the current server version
and catalog commit with a bug report so a maintainer can reproduce the combination.

## Applications and desktop sidecars

A catalog package runs in the server workspace. Blender, a browser or an office
program installed on your computer is a separate desktop application. Orbit can
connect supported controls for a particular desktop program, sometimes through
an add-on. Binding a window does not establish that every feature or keyboard
shortcut in that program has been implemented as a supported action.

Check the release-specific [Orbit guide](../orbit.md), the computer's connected
state and any add-on setup offered there. Report the program version, operating
system and exact action when a desktop integration fails.

For development, continue with [the public application authoring entry point](authoring.md).

# Your applications, assistants and computers in one workspace

oswarm is a self-hosted AI workspace for a household, team or company. It brings
separately installed applications together with Jarvis, the workspace assistant,
and specialist assistants inside applications. Orbit connects supported computers
and browsers when a task needs their controls.

![Product concept map: applications, Jarvis and Orbit share the native kernel's admitted execution and persistent data.](assets/workspace-at-a-glance.svg)

**Keep the work visible.** Applications hold the editable project or saved record;
their specialists operate through declared tools. Jarvis provides the workspace
conversation, and Orbit connects supported local controls with permission.
Follow [a visual workflow](processes/README.md) or explore
[the architecture](architecture/native-kernel.md) to see how these responsibilities connect.

Start with something you need to do: organize a job search, study a topic, work
on a document or inspect an operational alert. Open the application that owns
that work, keep its records there, and ask its assistant for help with the same
context. Jarvis provides a conversation across the applications available to
your account.

Explore the [product tour and screenshots](https://oswarm.ai/) to see a working
installation. Use the [release guide](releases-and-compatibility.md) to distinguish
published defaults from newer catalog work before choosing an installation.

## Start with a workflow

These examples describe application purposes. Review each package's requirements
and the loader's readiness result on your server before using it.

| You want to | Start in | A small first workflow |
| --- | --- | --- |
| Organize a job search | [Intelligent Career](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/main/career-hunter) | Save an opening, maintain your career profile and review a tailored resume. Preparing a document and submitting an application are separate steps. |
| Understand household money | [Finance](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/main/finance) | Import a supported statement, review transactions and use the planning tools. Connected-account features need their own setup. |
| Learn and practice | [Little Monsters](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/main/little-monsters) | Open a lesson, practice a skill and work with the tutor using the materials available to the class or learner. |
| Make an editable visual | [Create](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/main/create) | Change a layer or shape, save and reopen the project, then try assistant-driven edits. |
| Work with 3D | [Scene Studio](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/main/scene-studio) | Open a scene and inspect its preview and exports. Its server engine and a desktop Blender connected through Orbit are separate integrations. |
| Follow an operational problem | [Intelligent Operations](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/tree/main/intelligent-operations) | Connect a monitoring source, inspect an observed alert and follow the investigation workflow. |

The [native catalog](https://github.com/emeraldcoastsystemsgroup/oswarm-apps) groups further
applications by purpose. The [application guide](applications/using-applications.md)
explains installation, access, dependencies, connections and updates.

## How the assistance fits your work

**Jarvis** is the workspace conversation. It can answer a request or hand work to
an available application's specialist. The specialist's tools and data belong to
that application and remain subject to the person's access.

**An application** gives the work a place to live: a job board, project, lesson,
document or operational record. Its manual controls and saved results let you
inspect what happened. Verify a requested change in the application itself.

**Orbit** connects a particular computer. Supported browser or desktop actions
use that computer's sign-in, integrations and enabled permissions. Discovering a
program or docking a conversation beside it does not establish support for all
of its actions. Follow [Orbit setup](orbit.md) for the release you install.

## Choose where the workspace runs

The published server runs on infrastructure you control. The guided installer
prepares the server, database, initial administrator and a reviewed application
catalog. You sign in, connect an AI provider and select the applications and
people who need access. Additional engines and local models have their own
resource requirements.

Your installation retains its database and persistent files. Requests can still
go to the model providers and external services you configure. See
[the system overview](overview.md) for data and execution responsibilities.

## What you download and what you can extend

The server is distributed as a container image with separate
[binary terms](../BINARY-LICENSE.md). Its current kernel source is maintained
privately. Public installers, templates and documentation live in
[oswarm](https://github.com/emeraldcoastsystemsgroup/oswarm); public application
packages live in [oswarm-apps](https://github.com/emeraldcoastsystemsgroup/oswarm-apps).
Review each application's own licence and requirements separately.

The public catalog is an export of maintained application source. It includes
newer native-runtime work as well as historical references. The older public
`oshal` source repository describes a previous distribution. Use the
[repository guide](releases-and-compatibility.md#which-repository-to-use) to choose
the correct entry point and the [authoring guide](applications/authoring.md) to
start developing with public resources.

That repository also carries a clearly separated [current native kernel manual](https://github.com/emeraldcoastsystemsgroup/oshal/tree/main/docs/kernel):
product architecture, execution, security/data, package contracts, operations and
diagrams are documented publicly while the maintained kernel source stays private.

## Your first working workspace

1. [Install the server and sign in](getting-started.md).
2. Add your AI provider connection and verify a small request.
3. Install one application, assign access and complete its required setup.
4. Try a small manual workflow, then ask the application's assistant for help.
5. Connect a computer through Orbit when the workflow needs supported local controls.

For a problem, use [troubleshooting](troubleshooting.md) and [support](support.md),
including the server, application and Orbit versions involved.

# Open Swarm Orbit computer setup

Swarm runs your server. **Open Swarm Orbit** connects a computer to that server.
Its **Orbit Browser** add-on connects Chrome or Edge on that computer. Install
Orbit on every computer you want to control, then open it and complete Computer setup.

For the server setup sequence, read [getting started](getting-started.md). For a
failed connection or action, read [troubleshooting](troubleshooting.md#orbit-connects-but-a-browser-or-desktop-action-fails).
The versioned browser-installation and verification notes below describe the
release named in them; check your downloaded release's notes for newer behavior.

1. Enter your Swarm workspace address. For a server on this computer, use the
   address the Swarm installer printed.
2. Choose **Open workspace and sign in** and sign in with your own account.
3. Choose **Allow control of this computer** when you want to allow its tools.
4. Choose **Connect browser** and follow the instructions shown there. Once the
   production Chrome listing is available, this opens its installation page;
   approve **Add extension** in Chrome or Edge, then return to Orbit. A supported
   Debian installation can already have the bundled browser integration enabled.
5. Orbit checks the connection automatically. **Finish setup** becomes available
   after sign-in, control, and browser checks pass. You can explicitly choose
   **Continue without browser controls** and return to setup later.

Open Swarm Orbit 0.7.1 includes the native helper and Orbit Browser. Its Chrome Web Store item
(`aklbpgcigmeidmaiebpohcmnjioihecb`) is assigned and submitted, and the listing
is waiting for Google's review. Until that listing is public, Connect browser
explains that publication is pending; do not describe 0.7.1 as a completed
production browser installation.

Browser installation requires the browser’s confirmation because the add-on can
read requested pages and perform actions in your signed-in browser. Automatic
pairing uses the bundled local helper; the production flow uses no copied code
or developer mode. See [Orbit Browser privacy](https://oswarm.ai/privacy/#orbit-browser).

With your own computer unlocked and signed in, Orbit can perform supported
browser clicks, typing, navigation, and ordinary Continue or existing-account
sign-in actions requested through your workspace. Local and cloud models use
the same computer permissions. Disable computer control in Orbit to refuse
further commands.

## Download Orbit

Every Orbit release, newest first, is on
[oswarm-releases Releases](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases);
Windows and Linux are published as separate releases, so pick the newest one that lists your
platform's file, and verify it against that release's `SHA256SUMS.txt`. A Swarm server also serves
the Orbit builds it was released with on its own download page.

## Open Swarm Orbit 0.9.4 (Windows x64)

[Open Swarm Orbit 0.9.4](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.9.4)
is the Windows x64 companion release verified for this guide (`Open-Swarm-Orbit-0.9.4-win-x64-setup.exe`,
portable `Open-Swarm-Orbit-0.9.4-win-x64.zip`, and `SHA256SUMS.txt`). Linux
packages remain published in
[Orbit 0.7.40](https://github.com/emeraldcoastsystemsgroup/oswarm-releases/releases/tag/orbit-v0.7.40).

Highlights in **0.9.4**:

- **Windows Blender bridge:** wires Orbit's Blender add-on bridge on Windows,
  locates `blender.exe` from saved bindings, open windows, `PATH`, and standard
  install folders, waits for Blender to close before installing the bundled
  add-on, and surfaces `blender` in Bound Apps for Scene Studio workflows.
- **Orbit Browser `0.16.34` tab lifecycle & parallel screen reading:** closes
  automation tabs cleanly when a run ends while preserving user tabs, and
  parallelizes two-pass desktop screen reading for lower latency.
- **Terminal line visibility:** ensures typed shell lines containing marks, and
  the text cursor following them, remain visible in terminal output views.

The Windows installer is not code-signed; if SmartScreen prompts, choose
**More info** and **Run anyway**, then verify your download against
`SHA256SUMS.txt`.

## Server controls

Open **Server controls** in Orbit’s menu. Under **Run on**, choose **This
computer** or **Another computer over SSH**. Select the Docker installation or
supported Linux user service and enter its installation folder when needed.
Choose **Status**, **Start**, **Stop**, **Restart**, or **Recent logs**.

SSH uses this computer’s existing keys and known hosts, with noninteractive
authentication. Establish ordinary SSH access before using these controls.
The controls run independently of the Swarm server, allowing Start when that
server is stopped. Kubernetes management currently uses the npm commands in
the [Kubernetes guide](../install/kubernetes/README.md).

## Verification scope

The **0.9.4 Windows x64** release artifacts were built locally from the merged
release commit with all five native Windows Rust helpers (`orbit-windows.exe`,
`orbit-input.exe`, `orbit-uia.exe`, `orbit-credential.exe`, `orbit-wake.exe`),
the Windows Blender bridge (`windows-blender.js`) and bundled Blender add-on
archive verified inside the packaged app and checksummed in `SHA256SUMS.txt`,
alongside unit and contract tests for Windows Blender discovery and setup.

The [November 30 public-release check](release-validation-2026-11-30.md) exercised
the checksum-verified Orbit **0.7.40 npm archive** against the default server
image and catalog: enrollment, private credential storage, profile reading and
idle polling passed with control disabled. It did not exercise Electron,
desktop application controls or browser installation. The older, separately
qualified installer scope below remains specific to its named version.

The 0.7.1 Windows x64 installer passed actual installation, first-run setup,
Chrome/Edge native-host registration for the assigned store item, native
messaging, and uninstall on a disposable Windows runner. The Linux x64 and ARM64
Debian packages and AppImages passed installed first-run, bundled native helper
and browser host registration checks on disposable Linux runners, and both
Debian packages uninstalled cleanly. Those checks do not establish authenticated
physical desktop control, Chrome Web Store installation, or live SSH control;
those remain separate acceptance work.

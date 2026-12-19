# Application product guide

This guide covers **91 public packages**: **89 packages** in catalog snapshot [38f5f025](https://github.com/emeraldcoastsystemsgroup/oswarm-apps/commit/38f5f0251180da1bc98f5ece3fa12043e931c40e) (reviewed December 17, 2026) plus **2 newly admitted packages** ([Business Advocate](advocate.md) `1.0.0` and [Business Ledger](business-ledger.md) `1.2.0`, admitted December 19, 2026 and queued for the next `oswarm-apps` snapshot cut). It explains purpose, a first workflow, setup, access, data and the limits of available release evidence. Collections, experience shells, background services and standalone editors are distinguished in their pages.

Names and descriptive wording follow current Open Swarm naming. Version numbers and contract links remain pinned to the named snapshot; a wording change does not mean a new package version is installed.

The default installer selects catalog `ecfc2d8386ba09ca79c49d487caeff65d3ceb9ec`. The version column identifies what it contains; **Absent** means a newer catalog is needed before that package can be considered. Neither presence here nor a manifest's active/ready label certifies that a workflow passed on a particular server. Read [release validation](../../release-validation-2026-11-30.md) before choosing a combination.

Install and review updates through App Loader. Begin with [using applications](../using-applications.md), and use each page's package notes for deeper configuration.

| Application | Purpose | Snapshot version | Default catalog version |
| --- | --- | --- | --- |
| [Aero Lab](aero-lab.md) | Persistent-flight design lab — shape a solar-endurance aircraft with real sliders (span, area, aspect ratio, battery, cells, buoyancy fraction, site, season), run it through the validated aerosim engine (wing polar, 24 h energy limit cycle, admissibility screen), read the verdict with real plots (SOC trace, polar, drag buildup, margins), and download the build package (STL / DXF / BOM). | 1.4.8 | 1.4.5 |
| [AI Bake-Off](bake-off.md) | Race one job across every AI lane you already have — each bot x harness x provider pairing — grade every output on the shared quality judge against your own rubric, and get one recommendation: the cheapest lane that still clears your quality bar, and what switching saves per month. | 1.1.10 | 1.1.9 |
| [AI Office](presentations.md) | Edit PowerPoint slides, Word documents and Excel workbooks in place, with selectable content, typed properties, revision history, real Office exports and a pinned Concierge. | 2.20.23 | 2.20.3 |
| [Ambient Recall](person-model.md) | Ask what someone said across your own ambient transcripts, maintain your continuously learned personal profile (identity, address, contact details, preferences, and household facts), and build Eavesdrop Business Cards for people in your conversations — exact counts, verbatim quoted receipts with assistant-voice playback, open asks and commitments beside their source quotes, per-person consent controls, and weekly topic trends. | 1.2.8 | 1.2.4 |
| [Animatronics](animatronics.md) | The motion layer for a Halloween prop or any servo animatronic. | 0.2.9 | 0.2.6 |
| [Audio Studio](audio.md) | Multitrack audio workstation, stem isolation, DSP effects, dynamic mixing, and mastering with Jarvis and concierge voice assistant. | 1.2.7 | 1.2.1 |
| [Bot Forge](codex-packer.md) | Describe a task you want automated and the Forge interviews you (the task, its input, what it produces, how you know it worked, the trigger, what it may change and what it must not keep), then drafts a single-purpose application and lets you Inject it live into your personal scope after reviewing a clear Permission Preview — with zero git commit or manual App Loader step required. | 1.3.2 | 1.3.1 |
| [Brand Graphics](brand-graphics.md) | Edit and save brand briefs with an AI partner, render motion clips in your brand kit or the Open Swarm look, preview and download MP4s, and hand source into document and video editing. | 1.4.6 | 1.4.1 |
| [Business](business-experience.md) | Your schedule, projects, documents and explicitly connected business applications. | 1.0.6 | 1.0.5 |
| [Business Advocate](advocate.md) | Keep your Swarm grinding on a real goal without drifting or spending money without you. Holds one charter and stage gates, shares a workspace across agents, wakes on a cycle to check progress and stuck/drift limits, queues unbiased spend and decision briefs in Cockpit Approvals ($0 autonomous spend), and writes grounded executive reports. | 1.0.0 (next cut) | Absent |
| [Business Ledger](business-ledger.md) | Double-entry books for your business with per-business-line ledgers, immutable reversing entries, monthly period locks, integer-cents General Ledger account register drill-down, AR aging, sales-tax summary, bank-to-GL reconciliation, and accountant CSV statement exports. | 1.2.0 (next cut) | Absent |
| [CAD Studio](cad-studio.md) | Build parametric CAD parts with selectable base and feature properties, native geometry rebuilds and STEP exports. | 0.5.13 | 0.5.1 |
| [Calendar Preparation](calendar.md) | Add, change and cancel meetings on your Google Calendar or in this app once you approve each one, single or repeating; see your upcoming Google Calendar events live, prepare reviewed gift, meal, travel and meeting plans, and receive an opt-in cited brief before a meeting. | 1.5.1 | 1.2.3 |
| [Calling Assistant](calling-assistant.md) | Configurable phone tasks with a reusable tool, operator bot, workflow, audio tests and call reports. | 0.1.16 | 0.1.14 |
| [Camera Ops](camera.md) | Remote camera control — connect to a GoPro (and other Wi-Fi/USB cameras) and drive it: start/stop recording, take photos, switch modes, change settings, and run a low-latency preview. | 1.2.10 | 1.2.1 |
| [Capability Ideation](capability-ideation.md) | Describe a business process as a ticket and Capability Ideator proposes up to three tools or integrations for it, each with the inputs, steps, what it needs to verify and how to measure it. | 1.0.2 | 1.0.1 |
| [Capability Ideator](capability-ideator.md) | Discover sourced tools and integration opportunities for business processes, grounded in installed applications and explicit connection requirements. | 1.1.11 | 1.1.9 |
| [Career Coaching](career-coaching.md) | Share a summary of your job search with your career coach for a few days, and stop sharing whenever you like. | 0.1.3 | Absent |
| [Circuit Lab](circuit-lab.md) | A local circuit and mechanism lab the swarm can drive. | 0.9.9 | 0.9.3 |
| [Classroom](classroom-experience.md) | Classwork, class schedules and personal learning through existing school roles and roster rules. | 1.0.7 | 1.0.6 |
| [Cloud](cloud.md) | Inspect and operate your Google Cloud by chat. | 1.3.2 | 1.3.1 |
| [Commons](commons-experience.md) | Your applications, shared rooms and conversations, with existing household and team boundaries. | 1.1.8 | 1.1.8 |
| [Create](create.md) | Generate a picture from a sentence, or draw one in editable layers. | 1.20.11 | 1.20.1 |
| [Creative Studio](creative-studio.md) | Edit and save story briefs and selectable storyboard scenes, with revision history, an AI partner and real editing handoffs. | 1.5.3 | 1.5.1 |
| [Daily Trade Recap](daily-trade-recap.md) | Review saved trade-recap work and receive owner-qualified recorded-report updates in Jarvis. | 1.3.11 | 1.3.9 |
| [Design Studio](design-studio.md) | The design-to-build process as one application, for anything. | 0.4.17 | 0.4.10 |
| [Developer Workspace Index](dev-workspace-index.md) | Build a bounded, dev-console-only index of the local Open Swarm documentation and ask Jarvis for cited developer references. | 0.2.7 | 0.2.5 |
| [Drone Ops](drone.md) | Drone fleet automation control — arm, take off, fly waypoint missions, and coordinate multi-drone fleet plans inside a hard geofence with deterministic separation checks. | 1.4.4 | 1.4.0 |
| [Drone Relay](drone-relay.md) | Design a chain of mini drones that relays commands and telemetry drone to drone so one can work beyond the base link: size the hop from a link budget on ESP-NOW, Wi-Fi Direct, Wi-Fi mesh, BLE, LoRa or Wi-Fi HaLow, place the relay slots and spares, fail a relay in a simulated scenario and read how long the tip was out of reach and when the chain closed the gap and was restored — with the on-board and controller rules a companion firmware carries, and the signed, source-routed envelope shown hop by hop. | 0.5.3 | 0.5.1 |
| [Dungeon Master](dnd.md) | Play D&D with an AI Dungeon Master on a cinematic shared board: claimed heroes and visible AI companions follow an explicit move, action, target, dice, result, and advance loop with natural narration, saved characters, multiplayer join codes, playback, and rewind. | 0.22.14 | 0.22.4 |
| [Eats](eats.md) | AI food-delivery concierge: the real restaurants near your delivery address from Google Places, your tastes and allergies remembered, and a one-tap hand-off into Uber Eats at your address with the restaurant you chose. | 1.5.10 | 1.5.5 |
| [Embodied Swarm](embodied.md) | Drones are the eyes, a detached rolling six-axis arm is the hands, the swarm plans and you hold command — and the machine knows only what its sensors have seen. | 0.20.7 | 0.20.3 |
| [Engineering shelf](engineering-shelf.md) | One role for the engineering applications. | 1.0.0 | Absent |
| [Fantasy Football](fantasy-football.md) | Manage the fantasy football team you actually have. | 0.4.5 | 0.4.0 |
| [Feeds](feeds.md) | Your connected message feeds in one place — live stream, activity trends, hot channels, and trending topics over your own Slack messages. | 1.2.8 | 1.2.6 |
| [Finance](finance.md) | Your household money in one place. | 1.8.9 | 1.6.0 |
| [Finance](finance-experience.md) | Opens Finance as one application, with your money, trades, markets and world events and the work running on them. | 1.0.1 | 1.0.1 |
| [Futures Research](futures-research.md) | Walk-forward CME and Micro futures study reviews, proposal review queue, and forward-call grading with explicit adoption in Intelligent Trades and zero order execution. | 1.2.0 | 1.1.1 |
| [Game Show](game-show.md) | AI game night that plays like the real TV show. | 0.13.3 | 0.13.3 |
| [Games](games.md) | A focused cockpit toolbar with direct launchers for the AI Dungeon Master and Game Show. | 1.1.3 | 1.1.1 |
| [Get a Ride](rides.md) | AI Uber Rides concierge on a real map — set pickup and destination by pin or address, see the measured distance, compare ride types with labelled fare estimates, and hand off a ready deep link you confirm and pay in your own Uber app. | 1.5.11 | 1.5.8 |
| [Hello Open Swarm](hello-oshal.md) | The minimal working example — two route modules (one application route plus the /_smoke readiness route) and one ribbon tile. | 1.2.9 | 1.2.5 |
| [Home](home-experience.md) | Your schedule, shopping list, household updates and explicitly connected applications in the established Home layout. | 1.0.8 | 1.0.7 |
| [Home Workspace](workspace.md) | One home ribbon for Smart Home, Switchboard, Social, Intelligent Career, Storage and Video Studio. | 1.0.2 | 1.0.1 |
| [Identity Hub](identity.md) | Every account you've connected, in one place — click to jump straight into Gmail, LinkedIn, your smart-home app, and more, reconnect a login that's expired, or connect a new one. | 1.2.10 | 1.2.7 |
| [Intelligent Career](career-hunter.md) | Search employers' public job feeds, score selected recent openings against your private career profile, and save jobs to your board. | 1.86.4 | 1.58.0 |
| [Intelligent Career](intelligent-career.md) | One front door for your job search: the board, search, resume and strengthen tools and your profile picture, with account setup inside Career Settings and optional Social workspace access when your role allows it. | 1.1.15 | 1.1.13 |
| [Intelligent Communication](email-summarizer.md) | Your inbox, calendar, social channels and day in one surface. | 1.8.6 | 1.8.1 |
| [Intelligent Operations](intelligent-operations.md) | Watch monitored installations and recorded server health: last-heard times, firing alerts, and healthy, degraded or unknown assets. | 1.9.23 | 1.9.1 |
| [Intelligent Processing](intelligent-processing.md) | A queue for self-monitoring alerts that need a root cause: file the alert as a ticket and it runs Intelligent Operations' RCA pipeline (investigate, review, revise), proposing a fix for an operator to run. | 1.1.2 | 1.1.0 |
| [Intelligent Sports](intelligent-sports.md) | One front door for sport. | 1.0.5 | 1.0.3 |
| [Intelligent Trades](trading.md) | Your stock portfolio and trading desk. | 1.62.12 | 1.55.0 |
| [Jarvis](jarvis-experience.md) | Your assistant briefing, conversations, agenda and admitted applications. | 1.1.7 | 1.1.7 |
| [Job Apply](job-apply.md) | Choose which connected device Career and Jarvis use when applying to jobs. | 1.2.0 | 1.1.10 |
| [Kalshi Prediction Markets](kalshi.md) | Browse Kalshi's open event contracts with a verdict on every one, and ask the quant why a bet is bad or good. | 1.10.7 | 1.9.1 |
| [Kid Lens](youtube-kids.md) | Upload your YouTube Takeout watch history for each child in your household (up to 8 profiles) and get a parent-friendly brief on what each kid is into — top interests, what the unfamiliar channels actually are, gift ideas, and conversation openers. | 1.4.2 | 1.4.0 |
| [Life](life.md) | One desk for everything lifestyle: movies & TV, music, food delivery, rides, shopping, travel, payments, and the weekly AI Bake-Off — each already its own app, gathered here so you don't have to hunt the full catalog for them. | 1.0.3 | 1.0.2 |
| [Little Monsters](little-monsters.md) | SAT and ACT Study Lab with a shared question bank, private answer and timing history, progress dashboard, saved topic training, monster-taught lesson videos and a Jarvis study coach, plus class lectures, flashcards and tutoring. | 1.10.1 | 1.9.2 |
| [LoRA Studio](lora.md) | Owned character identity and dataset captions with in-place editing, worker-confirmed synchronization and guarded training. | 1.10.14 | 1.10.4 |
| [Marketing](marketing-suite.md) | One front door for taking a product to market. | 1.1.5 | 1.1.3 |
| [Marketing Engine](marketing-engine.md) | Takes a built Open Swarm product to traffic, users, and revenue: campaign board with stage-gated intake, per-channel consent (explicit opt-in, default OFF), UTM-tagged links, a deterministic metrics scorecard, experiment registry, budget proposals a human approves, and weekly review tickets worked by inline concierge bots only after human approval. | 0.6.11 | 0.5.8 |
| [Motion Studio](motion-studio.md) | Edit saved motion compositions with selectable layers, video and audio clips, motion blur, native properties, inline captions, keyframes, masks and photos. | 0.4.18 | 0.4.2 |
| [Movies & TV](movies.md) | AI movies & TV concierge — search films and shows, see where they're streaming, watch trailers, get recommendations, build a watchlist, and find showtimes. | 1.1.10 | 1.1.7 |
| [Ocean Lab](ocean-lab.md) | Ambient-energy design lab — model a machine that moves on tidal and current flow or on the soil thermal gradient, size its rotor with real blade-element momentum theory, and export printable geometry. | 1.3.8 | 1.3.5 |
| [Orbit](orbit-experience.md) | Explore your admitted applications, relationships and recent work in the Orbit map. | 1.1.8 | 1.1.8 |
| [Payments](payments.md) | Take payments through your own Stripe, Square or PayPal account. | 1.1.6 | 1.1.5 |
| [Payroll](payroll.md) | Run payroll for your team, ADP-style, then pay, file and RECONCILE from the same place. | 2.4.3 | 2.3.7 |
| [PDF Workbench](pdf-workbench.md) | Select and edit actual PDF text, images and shapes in a shared document workspace. | 0.4.8 | 0.4.1 |
| [Phone & Device Control](phone-control.md) | Unified live-image console for computers (pointer in touch or mouse mode, keyboard, special keys, monitors, file transfer, clipboard, lock on end), RDP host setup with a port check, Android phones and Fire TV / Android TV over Wi-Fi, and iPhone AirPlay screen mirroring (UxPlay) with calibrated Bluetooth pointer & keyboard (`OSHAL-KB`), dedicated Phone/TV and Connection Concierge, screenshots, session recordings, quality presets, chat and whiteboard overlays. | 1.20.6 | 1.15.0 |
| [Portrait Studio](portrait-studio.md) | Turn your own photo of a person or a pet into a portrait worth framing: a professional headshot, a character portrait with the face in a themed costume and scene, or one group scene with every face from a single photo. | 1.17.15 | 1.17.6 |
| [Print Ingest](print-ingest.md) | An inbound virtual printer for the swarm: a document printed to the Open Swarm virtual printer, or sent to its inbox, is filed into the swarm's knowledge, never printed on paper. | 0.5.4 | 0.4.0 |
| [Publishing Studio](publishing-studio.md) | Original-owned bounded English print and animated layouts, starter templates, linked stories, styles, masters, subject cutouts, comments, social scheduling and native Typst PDF/PNG/MP4 output. | 0.5.18 | 0.5.3 |
| [Pumpkin](pumpkin.md) | Animated talking jack-o'-lantern Halloween prop - project a glowing procedural pumpkin face into an inflatable, with a lip-syncing mouth. | 1.4.5 | 1.4.0 |
| [Sat Ops](sat-ops.md) | Satellite fleet plane — a 3D orbit console with fleet attitude telemetry (MEKF health, wheel momentum, ADCS mode), ground tracks and pass windows from SGP4, pairwise conjunction screening, and an approval-gated command console (point / detumble / desat / safe). | 1.2.8 | 1.2.5 |
| [Scan to Print](scan-to-print.md) | Scans and 3D-prints objects. | 0.10.14 | 0.10.1 |
| [Scene Studio](scene-studio.md) | Edit Blender objects, materials and keyframes, and Godot scene-node transforms, within saved native projects. | 0.4.13 | 0.4.4 |
| [Shopping](purchasing.md) | Keeps your grocery and shopping list and makes the grocery order from it. | 1.5.3 | 1.4.8 |
| [Smart Home](home.md) | Control your smart home by chat. | 1.9.5 | 1.8.0 |
| [Social](social.md) | Listens to your feeds, surfaces trends, and drafts posts and replies from your input — then publishes to multiple platforms at once (LinkedIn + Facebook + X). | 1.7.7 | 1.7.3 |
| [Spaces](spaces.md) | Turn a real space into an explorable 3D scene. | 0.10.4 | 0.10.1 |
| [Sports Edge](sports-edge.md) | Follow a team and really know its next game. | 0.12.6 | 0.12.1 |
| [Spotify](spotify.md) | AI music concierge — search your Spotify, see what's playing and your playlists, get recommendations from your taste, and build playlists on your account. | 1.1.10 | 1.1.8 |
| [Storage](storage.md) | Your storage hub: choose where Open Swarm saves generated code vs files (GitHub / Dropbox / Open Swarm local), upload files to your connected cloud storage (Dropbox, Google Drive, OneDrive, GitHub, or Open Swarm local), and browse your files. | 1.4.5 | 1.4.2 |
| [Studio](studio-experience.md) | Applications, recent work and conversations in your established Studio workspace. | 1.1.8 | 1.1.8 |
| [Switchboard](switchboard.md) | Every line, one board. | 0.7.6 | 0.7.0 |
| [System](system.md) | One desk for account infrastructure: Identity Hub, Storage, and Cloud accounts — each already its own app, gathered here so you don't have to hunt the full catalog. | 1.0.3 | 1.0.2 |
| [Travel](travel.md) | AI travel concierge (ADR-059) — search flights through Duffel, see an honest price read from the swarm's shared price history, watch routes for a fare drop, and book via a deep-link handoff. | 1.3.9 | 1.3.3 |
| [Venture Plan](venture-plan.md) | Turn an idea into the venture document set a real decision needs — bill of materials, landed cost, channel margin, profit, cash and working capital, schedule, org, funding ask. | 1.5.9 | 1.5.4 |
| [Video Studio](video.md) | Edit video clips, captions, audio and transforms on a saved timeline; export real video and bring generated clips into the editor. | 1.14.18 | 1.14.1 |
| [Vids Studio](vids.md) | Saved editable video briefs with native AI source operations, recorded clip preview and handoff to the Video editor. | 1.6.13 | 1.6.6 |
| [World Intelligence](world.md) | Shared world intelligence — multi-source news feeds classified into a bias-aware sentiment graph read through Open Swarm's own observed outlet ratings (each source's lean and reliability against the other sources, with the counts and dates behind it), entity co-mention graph, and historical series. | 1.4.11 | 1.4.8 |

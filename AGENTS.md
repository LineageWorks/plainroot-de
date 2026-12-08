# PlainrootDE Project Family

This directory holds shared instructions and private or consumer projects for
the PlainrootDE project family. The development workspace contains four
independently cloneable aggregate roots: `plainroot-desktop/` for desktop
services and system applications, `plainroot-api/` for reusable libraries,
`plainroot-desktop-consumers/` for Calculator, Editor, File Manager, RSS, and Terminal, and
`plainroot-desktop-consumers-extra/` for Billiards. Each root owns its `Justfile`,
build tree, and component pins. Keep the parent directory available for private
project material and independent projects that consume the development
libraries; do not assume its sibling directories are duplicate checkouts or
remove them without an explicit request and an inventory.

Use branches or separate clones for large changes or replacements when the
user requests them, or recommend that workflow when it will make a change
safer to review. Keep independent consumer projects separate unless the user
promotes them into the desktop. `plainroot-editor` is owned by the
`plainroot-desktop-consumers` root.

## Product direction

The long-term goal is a complete Wayland desktop experience for PlainrootOS
and PlainrootDE. Planned applications include wallpaper and ambient scenes,
a panel, a screen lock, settings, a terminal, a text editor, and supporting
desktop services.

The initial desktop consumer is `plainroot-wallpaperd`. Extract shared libraries
only after its boundaries have been exercised by a working application.

## Planned shared platform

The platform should eventually be divided into focused shared libraries:

```text
plainroot-core
├── plainroot-config
├── plainroot-settings-client
├── plainroot-audio
│   └── plainroot-audio-visualizer
├── plainroot-render
│   └── plainroot-gfx-vulkan
├── plainroot-image
├── plainroot-wayland
├── plainroot-ui
└── plainroot-toolkit (application-facing integration layer)

plainroot-about (read-only About PlainrootDE toolkit application)
plainroot-editor (keyboard-first plain-text editor)
plainroot-ctl (user-facing command-line client, built on typed service clients)
plainroot-settingsd (session settings service)
```

Responsibilities:

- `plainroot-core`: errors, logging, paths, time, common values, and lifecycle
  utilities.
  Logging uses a versioned PlainrootDE C API and a private backend adapter. The
  application configures the process logger once; libraries emit component
  names and typed context fields. The initial synchronous stderr adapter uses
  spdlog. Keep backend types and configuration out of public APIs.
- `plainroot-config`: Lua 5.4 or 5.5 execution policy, XDG paths, typed values, schema
  validation, diagnostics, includes, migration, file watching, and
  transactional reload.
- `plainroot-settings-client`: typed access to the settings daemon and its
  change notifications; applications should not duplicate D-Bus protocol
  handling.
- `plainroot-settingsd`: persistent session-wide appearance and desktop
  preferences with change notifications. Keep app configuration, generated
  theme artifacts, and caches in their owning applications.
- `plainroot-audio`: PipeWire capture, normalized PCM frames, buffering,
  reconnect behavior, waveform access, and required Cava analysis.
- `plainroot-audio-visualizer`: renderer-neutral transforms from caller-owned
  audio snapshots to normalized visualization data. It does not capture audio
  or depend on UI or rendering backends; wallpaperd, `plainroot-ui` adapters, and
  other applications draw the returned data through their chosen path.
- `plainroot-render`: platform-independent scene and render-command interfaces.
- `plainroot-gfx-vulkan`: Vulkan device, resources, shaders, synchronization,
  swapchains, and frame scheduling.
- `plainroot-image`: synchronous decoding of supported raster formats into
  immutable, owned RGBA8 buffers. It has no renderer or window-system
  dependency; consumers choose when and where to upload decoded pixels.
- `plainroot-wayland`: display, outputs, layer-shell, input, scale, and surface
  lifecycle through compositor-neutral Wayland client APIs. Standard
  toplevels must not depend on Hyprland or another compositor's private APIs;
  optional protocols are capability-detected.
- `plainroot-ui`: extensible layout and widget contracts, text, focus, input
  dispatch, themes, animation, menus, and accessibility foundations.
  Applications can compose higher-level components or implement custom
  controls through stable public APIs.
- `plainroot-toolkit`: application bootstrap and lifecycle, event-loop
  integration, window and dialog APIs, and coordination between UI, Wayland,
  and rendering. It routes app-, window-, and modal-scoped reconfigurable
  shortcuts while applications retain ownership of binding configuration. It
  is the application-facing entry point built over the
  focused shared libraries; it hosts consumer-defined UI trees and windows
  without absorbing their backend ownership.
- `plainroot-appearance`: toolkit application for wallpaper-led appearance
  selection, generated-first theme previews, and desktop target integration.
- `plainroot-about`: independent, read-only informational application about the
  PlainrootDE project, built as a small `plainroot-toolkit` consumer.
- `plainroot-ctl`: user-facing subcommands for desktop services, implemented on
  the same typed client APIs as graphical applications. It is an executable,
  not a service-protocol library.

The libraries should have versioned public interfaces, explicit symbol
visibility, public/private header separation, installable headers, and Meson
dependency metadata. Implement complex shared libraries in C++ behind
versioned C-compatible public APIs using opaque handles and explicit ownership.
Provide thin idiomatic wrappers for C++ and, once contracts stabilize, Rust.
`plainroot-ctl` is a separately packaged executable. Keep backend-specific
Vulkan and Wayland types out of platform-neutral interfaces.

## Graphics and UI direction

The graphics libraries are reusable rendering foundations, not the complete
application toolkit. Wallpaperd should consume scene and graphics APIs.
Interactive applications should consume `plainroot-toolkit` for application
bootstrap, windowing, event integration, and common UI composition. The
toolkit builds on `plainroot-ui`, `plainroot-wayland`, `plainroot-render`, and
`plainroot-gfx-vulkan`.

The initial UI direction is Vulkan-backed through `plainroot-gfx-vulkan`, with
Wayland lifecycle and input supplied by `plainroot-wayland`. Keep Vulkan and
Wayland types out of `plainroot-ui` and `plainroot-toolkit` public APIs.
`plainroot-ui` owns semantic theme tokens and widget behavior;
`plainroot-toolkit` owns application lifecycle and coordinates window, input,
and rendering services. Keyboard navigation is a primary interaction model;
pointer clicks, text selection, and compositor-provided touchpad gestures
supplement it. The settings daemon owns the selected theme
identifier and persistent theme preferences. Applications consume translated
UTF-8 strings and keep their own message catalogs. `plainroot-config` typed
values and schemas may validate semantic theme snapshots, while theme data
stays versioned and data-only rather than using application Lua as its format.
See the canonical
[PlainrootDE toolkit roadmap](plainroot-desktop/plainroot-docs/plainroot-toolkit-roadmap.md) and
[PlainrootDE appearance roadmap](plainroot-desktop/plainroot-docs/plainroot-appearance-roadmap.md) for
decisions and delivery milestones. The
[audio visualizer roadmap](plainroot-desktop/plainroot-docs/plainroot-audio-visualizer-roadmap.md)
records its ownership and delivery plan. Project-family documentation is
tracked in the private `plainroot-docs` repository. These links resolve when
maintainers clone it under `plainroot-desktop/` as described in the Desktop README.

Avoid one giant library that owns rendering, Wayland, audio, configuration,
and widgets. Keep dependencies acyclic and make each layer independently
testable. Public boundaries should prefer stable opaque handles or carefully
controlled C-compatible interfaces even when the implementations use C++.

## Audio and DSP direction

Cava is a required build dependency for the platform's spectrum-analysis path.
It should be consumed through its public analyzer API. PipeWire capture remains
project-owned because other applications may need raw PCM, waveforms, effects,
or different analysis policies.

The first stage should provide `plainroot-audio` as a shared library. If several
independent applications later need one shared capture stream, add a separate
`plainroot-audiod` service using an explicit IPC or shared-memory transport.
Do not use D-Bus for high-rate audio frames or render data.

## Configuration and settings direction

Use a shared configuration library for common mechanics, but keep application
schemas separate.

Recommended ownership:

| Concern | Owner |
| --- | --- |
| Persistent desktop preferences | settings daemon |
| Theme, icon, cursor, color, and wallpaper selection | settings daemon |
| Lua loading, validation, and reload mechanics | `plainroot-config` |
| Panel layout and widget composition | panel configuration |
| Scene and animation behavior | wallpaperd configuration |
| Lock-screen behavior | lock configuration |
| Terminal behavior | terminal configuration |
| D-Bus settings protocol details | `plainroot-settings-client` |

Use separate application configuration files with shared Lua modules instead
of one large schema owned by every project. Persistent settings should remain
owned by the settings daemon; applications should subscribe to changes rather
than editing settings files directly.

## Shared skills

The `plainroot-skills` submodule owns the shared Plainroot skills. Initialize
the pinned checkout with `git submodule update --init plainroot-skills`. The
entries under `.agents/skills/` link to its canonical skill directories.

When writing source-level API documentation or generating the PlainrootDE
reference, follow the
[code documentation skill](plainroot-skills/skills/plainroot-code-documentation/SKILL.md).

When starting or changing a project in `plainroot-web`, follow the
[web project artifacts skill](plainroot-skills/skills/plainroot-web-project-artifacts/SKILL.md).
Maintain a Plainroot Modeler model and Plainroot Designer file for each project.
Add its portable Plainroot IDE profile when the IDE supports that workflow.

## Shared development scripts

`plainroot-scripts` provides shared Meson, locale, and repository operations.
Desktop pins it as a submodule and Games uses the sibling checkout. Follow
the [script usage skill](plainroot-skills/skills/plainroot-script-usage/SKILL.md)
when running shared commands and the
[script integration skill](plainroot-skills/skills/plainroot-script-integration/SKILL.md)
when reusing them from another project.

For a nested agent debug session, pass `--agent-project <project-name>` to
Desktop's `just debug-session`, or set `PLAINROOT_DEBUG_PROJECT` when using a
consumer wrapper. Use the project under review and leave its special workspace
hidden. The user can open it from the host panel.

## Consumer application localization

When creating or extending a user-facing consumer application, apply the
[PlainrootDE consumer localization skill](plainroot-skills/skills/plainroot-consumer-localization/SKILL.md).
Provide English source strings and complete German (`de`, Deutsch), Russian
(`ru`), Arabic (`ar`), and Hebrew (`he`) catalogs with the application.

## Findings from the existing settings implementation

The current settings daemon provides a useful foundation: a session D-Bus
service, validated properties, SQLite persistence, change notifications,
rollback behavior for ordinary I/O failures, and an application-side GTK
integration bridge.

Important conclusions:

- Keep persistent settings centralized rather than duplicating them in Lua.
- Hide D-Bus details behind a small typed client library.
- Treat application-side toolkit integration as necessary; a daemon cannot
  safely inject styling into every already-running toolkit process.
- Keep high-frequency rendering and audio data outside the settings service.
- Define ownership and migration rules before changing persistent key names.

## Project order

1. Build and stabilize wallpaperd in `plainroot-wallpaperd`.
2. Extract only the rendering abstractions proven useful by wallpaperd.
3. Extract image decoding into `plainroot-image` and use the shared API from
   wallpaperd and interactive applications that need file-backed images.
4. Extract PipeWire/Cava audio code when another consumer exists or the
   wallpaperd boundary is stable.
5. Extract the shared audio visualizer transformation used by wallpaperd and
   interactive applications. Pass normalized audio snapshots into it; leave
   source selection and capture ownership with each application or audio
   client.
6. Establish `plainroot-core` shared utilities, beginning with its versioned
   logging API and private spdlog adapter.
7. Create the shared configuration and settings-client libraries.
8. Provide `plainroot-settingsd` with Plainroot-owned D-Bus, systemd, and XDG data
   identities. Any prior settings import belongs in a one-time migration tool,
   not in the daemon's runtime API.
9. Complete `plainroot-wayland` around its initial ordinary-toplevel client API;
   extract wallpaperd's output and layer-surface lifecycle as optional
   capabilities and validate standard toplevels on Hyprland and another
   compositor before interactive consumers depend on it.
10. Stabilize `plainroot-ui` as the extensible widget, layout, theme, text, focus,
   and accessibility library, with supported composition and custom-control
   contracts.
11. Build `plainroot-toolkit` over `plainroot-ui`, `plainroot-wayland`,
   `plainroot-render`, and `plainroot-gfx-vulkan`, providing application bootstrap,
   window and dialog lifecycle, event routing, and render coordination.
12. Build `plainroot-about` as a small read-only toolkit application and
    end-to-end consumer.
13. Include `plainroot-editor` as a workspace toolkit application. Normal
    opens use the file-backed path from 8 through 256 MiB. Whole-document
    mode retains its 64 MiB limit. The development laptop is the minimum
    supported configuration for this release. See the
    [Editor release decision](plainroot-desktop/plainroot-docs/plainroot-editor-large-document-design.md#256-mib-release-decision).
14. Build `plainroot-appearance` as the first full-feature toolkit application,
    with wallpaper- and palette-derived themes as its primary workflow. Keep
    generator packaging decisions open during this rewrite.
15. Implement panel, lock, and terminal applications as consumers of
    `plainroot-toolkit` and the focused service libraries.
16. Add `plainroot-ctl` subcommands as stable typed service-client APIs become
    available; do not duplicate D-Bus or other service protocols in the CLI.
17. Introduce centralized audio service support only when cross-process sharing
    is demonstrably needed.

## Current plainroot-wayland findings

`plainroot-wayland` 0.14.0 provides display dispatch, live output snapshots,
keyboard and pointer input, and ordinary `xdg-shell` toplevels. It detects
layer-shell and text-input-v3 capabilities and reports compositor suspension
for supported toplevels. Applications use opaque C handles for these APIs.
When a compositor exposes pointer gestures, clients can receive swipe and pinch
sequences, including cancellation on focus or seat loss. Toplevels on the same
connection can establish a local transient parent before mapping. Surfaces
can opt in to fractional scaling when both fractional-scale-v1 and viewporter
are present. Output snapshots use compositor-provided logical geometry when
available and fall back to integer scale and transform.
The C probe and protocol tests live in the `plainroot-wayland` repository.

## Current wallpaperd findings

`plainroot-wallpaperd` currently provides the first working integration point for
the family: Wayland layer-shell output management, Vulkan rendering, Lua
configuration, plugin-owned views, PipeWire default-sink monitoring, and
required Cava spectrum analysis. Its analyzer supports up to 2048 spectrum
bins and processes capture in bounded 4096-frame chunks; visualizer views
reduce that data to their configured bar count.

The install boundary is now defined: Meson installs the daemon, shaders,
plugins, examples, documentation, and a foreground user systemd service.
Shared libraries should be extracted only after these installed boundaries and
runtime contracts have been exercised by another consumer.

## Naming

The organization name is Lineage Works. Use PlainrootOS for the operating
system and PlainrootDE for the desktop environment. Keep `plainroot-` prefixes
for libraries, utilities, executables, repository names, and related technical
identifiers; use `PLAINROOT_` for project environment variables and
`org.plainroot` for D-Bus names. Use Plainroot-owned XDG paths rooted at
`plainroot/`, and keep user-facing product labels consistent with PlainrootOS
and PlainrootDE.

## Version control

Every meaningful change in each project must result in a focused Git commit.
Before committing, run relevant checks, inspect the staged diff, and run
`git diff --check`. Preserve unrelated user changes and do not mix unrelated
cleanup with implementation work.

### AI credit

When an AI agent materially contributes to a commit, preserve the human Git
author and add this trailer to the commit message:

```text
AI-Assisted-By: Codex (GPT-5)
```

Use the actual agent name when a different agent performs the work. This rule
applies to every AI-assisted commit in every project under this directory.

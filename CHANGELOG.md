# Changelog

## Unreleased

- Keep obsolete announcements from replaying when accessibility is re-enabled.

- Keep focused File Chooser tiles visible after grid reflow.

- Pin the About text reflow and keyboard scrolling fix.

- Add component changelog baselines for the published PlainrootDE workspace.

- Fix text rendering with Arch’s optional emoji font and document the package.

- Publish semantic chart roles for Toolkit and Calculator plots.

- Keep hand-maintained Vim and WezTerm files when Appearance applies a palette.

- Install Godot and bundled component notices alongside the Games exports.

- Preserve valid Starship settings when Appearance exports a palette.

- Let assistive technology locate visible characters in scrolled text fields and Editor.

- Load the packaged Billiards interface from a relocated installation.

- Restore function keys and Insert in Terminal through the focused-widget input path.

- Pin the nested Hyprland workspace visibility check for debug captures.

- Discover wallpapers in the configured XDG Pictures folder across Appearance and plainroot-ctl.

- Support direct editing of standard text fields and areas through AT-SPI.

- Add undo and redo for committed desktop widget moves and resizes.

- Fix stale opacity pixels when a compositing layer and another part of the frame change together.

- Keep keyboard focus visible and cancel hidden drag selections when responsive layouts switch.

- Expose visible Markdown preview text geometry to assistive technology.

- Add Snake controller menu selection, steering, and pause controls.

- Align umbrella changelogs with the published `v0.1.0` milestone tags.

- Pin consistent, bounded standalone Agent Memory exports.

- Advance API pins for localized disclosure and dropdown accessibility actions.

- Advance API and Consumers for Terminal scrollback screen-reader review.

- Add DasCapital's read-only production view for the furniture scenario.

- Add File Manager's ordinary-file Templates pilot with collision-safe copying.

- Require six logical pixels to begin moving or resizing desktop widgets and
  cancel unfinished placement when focus or the output changes.

- Announce the active System Monitor process column to screen readers during keyboard navigation.

- Show the cause of failed theme application in plainroot-ctl.

- Reveal the focused System Monitor process column when navigating by keyboard.

- Expand the Games diagnostics for maximized Wayland windows and verify
  startup fullscreen on all six staged exports.

- Clean up development-session runtime files after private portal mounts close.

- Fix a Russian File Chooser layout error that prevented the portal from opening.

- Apply the selected locale when launching the Godot 3D demo.

- Keep punctuation in reading order in mixed-language Editor and IDE Markdown previews.

- Qualify the Godot 4.8 stable toolchain and pin the staged Games update.

- Apply the XDG config fallback to Places and bookmarks in both File Chooser entry points.
- Respect the XDG config directory fallback for File Manager Places and GTK
  bookmarks.
- Reduce UI layout CPU time by resolving widget margins together.
- Pin the independently versioned Plainroot Auth repository in the API workspace.
- Added source-level API documentation and Doxygen builds for searchable HTML
  and machine-readable XML. The shared code documentation skill covers writing
  contracts and verifying both references.
- Restore the active palette in running GTK 4 applications after theme changes.

## 0.1.0

- Install all five Consumer launcher icons in hicolor for other icon themes.
- Fix compact Relay layout and keyboard scrolling and give the Godot demo
  theme switch initial focus. Verify all six installed Games exports on Wayland.
- Keep solid wallpapers responsive to audio on the selected output, including
  after the private PipeWire service reconnects.
- Start at `v0.1.0` for each umbrella's integration milestones. Components keep
  their own release versions and schedules.
- Panel now avoids rapid frame retries on hidden Wayland outputs while
  continuing to update visible outputs.
- Keyboard cancellation in the native File Chooser restores focus to the
  invoking control. Verified that Orca announces the control after dismissal.
- Verified distinct keyboard focus and selection in Arabic and Hebrew RSS
  sort menus with enlarged text and high-contrast palettes.
- Editor keeps the displayed line and column in sync and restores the
  previous caret when undoing an input-method edit.
- Appearance announces Apply outcomes to screen readers.
- Terminal exposes the current viewport and caret to screen readers.
- Calculator fits enlarged localized Graph controls and scales axis labels
  and the chart focus outline with the theme.
- Verified desktop notification history, unread counts, and keyboard dismissal
  in English and Arabic.
- Isolated home-relative exports in agent debug and headless sessions.
- Fixed held shortcuts that could trigger a broader application action behind
  a window or modal binding.
- Updated Art with the Modeler review candidate and preserved the approved
  File Manager icon exports.
- Added the shared Freedesktop, gesture, keybinding, and pointer interaction
  skills to the workspace.
- Fixed clean Games exports on the pinned Godot editor and verified startup
  from all six staged executables.
- Made the Consumers stage relocatable when Terminal uses a workspace-local
  shared backend.
- Fixed date-sort label truncation in RSS by correcting shared dropdown sizing.
- Refresh runtime libraries when staging a reused Snake build.
- Restore Terminal typing and clipboard paste after switching windows.
- File Manager and File Chooser share local GTK bookmarks in Places.
- Wayland reports the correct logical size of fractional outputs so Panel
  reserves the appropriate work area.
- Toolkit Showcase and Billiards share a shortcut configuration loader.
  Existing files work unchanged and failed reloads preserve active bindings.
- Verified staged Vulkan recovery after a compositor disconnect on Labwc.
- System Monitor clears stale live readings during a provider outage and
  resumes updating when the provider returns.
- Appearance protects newer wallpaper assignments and effects from stale
  apply requests.
- Orca announces focus when opening or dismissing an Editor preview. Keyboard
  focus stays on the active control through live resize and larger Hebrew text.
- Verified Editor wrapping and keyboard scrolling on Labwc. Page Down now
  updates the accessible caret to match the insertion point.
- The Markdown preview title wraps at larger text sizes in narrow windows.
- C++ and Lua Todo share task rules with a headless fixture. Lua Todo search
  keeps focus while the list updates.
- Documented Arch Linux development dependencies and how to run staged and
  nested debug sessions. PlainrootDE has no official installation route yet.
- Added SDK support for bounded file and Lua reads through an open directory.
- System Monitor uses one directory for its manifest, views, and graph files.
  Verified native reload, concurrent source renames, and outside links.
- Fixed clipped System Monitor chart hints and CPU labels at larger text sizes.
- Calculator keeps keypad labels visible when the system text size increases.
- The IDE remembers each workspace's build system and toolchain choices
  across restarts.
- Build profiles can move between IDE workspaces through export and
  reviewed import.
- Storaged cancels pending local storage operations when their requester
  disconnects before dispatch.
- Fixed `plainroot-ctl network disconnect` for mount IDs copied from its
  network list.
- Fixed a shutdown race that could leave Storaged waiting for a bus event.
- Keep the current File Manager breadcrumb visible when the window narrows,
  including in Arabic and Hebrew layouts.
- Keep punctuation in reading order inside plain-text and Markdown file
  previews in Arabic and Hebrew sessions.
- Keep the Hebrew File Chooser preview heading visible in a narrow window.

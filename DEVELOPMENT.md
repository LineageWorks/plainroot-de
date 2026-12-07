# PlainrootDE development on Arch Linux

**PlainrootDE is in early development and has no official installation route.**
This guide installs third-party dependencies on an existing Arch Linux system
and builds PlainrootDE into a local development stage. The stage lives in the
checkout. It does not install a desktop login session or replace system
packages.

## Install the build dependencies

On an up-to-date x86_64 Arch Linux system, install the build tools and the
libraries used by the API and Desktop builds. Arch's library packages also
provide the headers and linker files for these dependencies.

```sh
sudo pacman -S --needed base-devel git just meson ninja pkgconf cmake python gettext

sudo pacman -S --needed \
  abseil-cpp at-spi2-core curl dbus glib2 glib2-devel icu jansson libarchive \
  libsecret libxml2 lua openssl re2 spdlog sqlite systemd-libs util-linux-libs \
  ffmpeg fontconfig freetype2 fribidi harfbuzz libxcursor libxkbcommon \
  shaderc vulkan-headers vulkan-icd-loader wayland wayland-protocols \
  giflib libavif libheif libjpeg-turbo libjxl libpng libraw librsvg libtiff \
  libwebp openexr openjpeg2 libcanberra libpipewire libpulse libqalculate
```

The compiler must support C++23. `glib2` supplies `libgio-2.0` and
`gio-2.0.pc`. `shaderc` supplies `glslc`. The `lua` package on Arch provides
the Lua development files used by the default build. The API also accepts
Lua 5.4. Rebuild the API and its consumers together when switching Lua ABIs.
[GLib package files](https://archlinux.org/packages/core/x86_64/glib2/files/)
· [Shaderc package](https://archlinux.org/packages/extra/x86_64/shaderc/)

### Install the Cava analyzer library

Plainroot Audio requires the Cava analyzer headers and library, version
0.10.6 or later. Arch's `cava` package provides the command-line visualizer.
An Arch development option is the community-maintained `libcava` package in
the AUR. Review its `PKGBUILD` and accompanying files before building it.
[Arch `cava` package files](https://archlinux.org/packages/extra/x86_64/cava/files/)
· [AUR `libcava` build recipe](https://raw.githubusercontent.com/archlinux/aur/libcava/PKGBUILD)

```sh
git clone https://aur.archlinux.org/libcava.git
# Review the package files, then run makepkg as your normal user.
(cd libcava && makepkg --syncdeps --install)
```

Verify that the build can find the analyzer. Meson checks `cava.pc` first
and falls back to `libcava.pc` if needed. For a library in a custom prefix,
add its `lib/pkgconfig` directory to `PKG_CONFIG_PATH` and make its shared
library available to the runtime loader.

```sh
if pkg-config --atleast-version=0.10.6 cava; then
  pkg-config --modversion cava
else
  pkg-config --atleast-version=0.10.6 libcava && pkg-config --modversion libcava
fi
```

## Prepare the runtime

Run the graphical examples from a terminal in an active Wayland session.
Install a Vulkan driver for the GPU in that session, such as `vulkan-radeon`
for AMD or `vulkan-intel` for Intel. `vulkaninfo --summary` lists the devices
the Vulkan loader can see. The default nested debug workflow uses Hyprland,
its `hyprctl` command, and WezTerm. A Hyprland host is required for the device
profiles and special-workspace options.
[Arch Vulkan setup](https://wiki.archlinux.org/title/Vulkan)
· [Desktop debug workflow](https://github.com/LineageWorks/plainroot-desktop#tasks)

```sh
sudo pacman -S --needed hyprland wezterm vulkan-tools gsettings-desktop-schemas noto-fonts
vulkaninfo --summary
```

- **Audio:** For audio-reactive wallpaper and the visualizer, use a running
  PipeWire session and a session manager such as WirePlumber. The `pipewire`,
  `pipewire-audio`, and `wireplumber` Arch packages provide this setup. On a
  PipeWire desktop, volume controls use its PulseAudio-compatible service
  from `pipewire-pulse`. `wpctl status` checks the session and its outputs.
- **File chooser and other portals:** Install `xdg-desktop-portal` and the
  backend for the host desktop. `xdg-desktop-portal-gtk` supplies a GTK file
  chooser fallback. Plainroot's own staged FileChooser routing is opt-in.
  [Arch portal backend support](https://wiki.archlinux.org/title/XDG_Desktop_Portal)
- **Captures:** Install `grim` for screenshots and `wf-recorder` if you need
  recordings. The project launchers keep the session log paths by run ID.
- **Localization:** Enable the desired `UTF-8` entries in `/etc/locale.gen`,
  then run `sudo locale-gen` and verify with `locale -a`. The launchers map
  `en`, `de`, `ru`, `ar`, and `he` to `en_US`, `de_DE`, `ru_RU`, `ar_EG`,
  and `he_IL`. `system` uses the session locale.

## Clone and build

Clone into a user-owned directory outside the dependency source checkout.
The umbrella pins the component versions. If a submodule requires access,
use credentials with permission to read it and rerun `just init` from the
umbrella root.

```sh
git clone --branch main --recurse-submodules https://github.com/LineageWorks/plainroot-de.git
cd plainroot-de/plainroot-desktop
just doctor --json
just stage
```

`just stage` prepares the API and Desktop builds and populates
`plainroot-desktop/.stage/usr`. Run it as your regular user. Its outputs and
the sibling Meson build trees provide the Plainroot libraries. Host libraries
such as GIO, Vulkan, and PipeWire still come from the host system. Run
`just build` before `just stage` when you need an explicit rebuild of a
configured tree. `just doctor --json` reports local paths and prerequisites.

## Run a staged development session

Use `staged-session` to keep installed programs and selected daemons on a
private D-Bus session with temporary XDG directories. Graphical programs
use your current Wayland display. Start with Settingsd and Notificationsd
for the examples below. `--existing-only` uses the current stage as-is or
reports what is missing.

From `plainroot-desktop`, open a staged shell, then launch About in that shell.

```sh
just staged-session --existing-only --daemons settingsd,notificationsd
plainroot-about
```

From another terminal in `plainroot-desktop`, use
`just attach-staged-session plainroot-about` to join the running session.
Exit the original staged shell or run `just stop-staged-session` from a
separate host terminal to stop it. When stopped from another terminal,
the original recipe can report status 143 (SIGTERM). For a one-off run
with its own session, use the following command after the persistent
session has stopped.

```sh
just run-staged-session --existing-only --daemons settingsd -- plainroot-about
```

## Run a nested debug session

Use `debug-session` for a separate nested Hyprland compositor with its own
Wayland socket, bus, and settings. It runs build-tree programs and accepts
an explicit executable after `--`. Run it from `plainroot-desktop` in your
host Wayland session.

```sh
just debug-session --existing-only -- ./build/plainroot-about/plainroot-about
```

On a Hyprland host, use `--phone`, `--tablet`, or `--laptop` to select the
window size and `--monitors` to add virtual outputs. This example selects
Hebrew and an additional virtual output.

```sh
just --set locale he debug-session --existing-only --laptop --monitors 2 -- \
  ./build/plainroot-about/plainroot-about
```

Use `Alt+Super+Shift+Q` inside the nested window to exit, or run
`just session-stop RUN_ID` in another host terminal. The launcher prints
the run ID and artifact directory. Use `just session-status --json RUN_ID`
and `just session-logs RUN_ID` to inspect failures. Append `--plan --json`
to the session options, before the `--` for an executable, to inspect the
resolved recipe without starting it.

## Build another workspace project

Consumers, Extra Consumers, Dev Tools, Games, and Agent Memory own their
own run and stage recipes. Build or stage them from their own directories.

- **Consumers and Extra Consumers:** Terminal needs `libghostty-vt` 1.0.2 or
  later. Its README shows how to provide the library and pkg-config metadata
  through a user-owned prefix. The other consumer applications use the base
  dependencies above. [Consumers](https://github.com/LineageWorks/plainroot-desktop-consumers)
  · [Terminal](https://github.com/LineageWorks/plainroot-terminal#build-from-plainroot-desktop-consumers)
  · [Extra Consumers](https://github.com/LineageWorks/plainroot-desktop-consumers-extra)
- **Dev Tools and Agent Memory:** Add `cairo` and `nlohmann-json` from Arch
  for Designer, or just `nlohmann-json` for Agent Memory alongside the base
  dependencies. Dev Tools builds against the API and the Consumers Editor
  library. See its build options for C++ import and debugger integrations.
  [Dev Tools](https://github.com/LineageWorks/plainroot-devtools)
  · [Agent Memory](https://github.com/LineageWorks/plainroot-agent-memory)
- **Games:** The Games recipes prepare the pinned Godot editor and export
  templates, use CMake and Ninja for extensions, and keep a separate stage.
  [Games](https://github.com/LineageWorks/plainroot-games)

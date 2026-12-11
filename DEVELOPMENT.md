# PlainrootDE development on Arch Linux

**PlainrootDE is in early development and has no official installation route.**
This guide installs third-party dependencies on an existing Arch Linux system
and builds PlainrootDE into a local development stage. The stage lives in the
checkout. It does not install a desktop login session or replace system
packages.

## Install Arch build dependencies

Use an up-to-date x86_64 Arch Linux system. If you need to refresh the package
database first, run a full upgrade with `sudo pacman -Syu`.
[Arch system maintenance](https://wiki.archlinux.org/title/System_maintenance#Partial_upgrades_are_unsupported)

Install the build tools and libraries used by the default API and Desktop
builds. The Arch library packages include the headers and linker files.

```sh
sudo pacman -S --needed base-devel git just meson ninja pkgconf cmake python gettext

sudo pacman -S --needed \
  abseil-cpp at-spi2-core curl dbus glib2 icu jansson libarchive \
  libsecret libxml2 lua openssl re2 spdlog sqlite systemd-libs \
  tomlplusplus util-linux-libs ffmpeg fontconfig freetype2 fribidi harfbuzz libxcursor libxkbcommon \
  shaderc vulkan-headers vulkan-icd-loader wayland wayland-protocols \
  giflib libavif libheif libjpeg-turbo libjxl libpng libraw librsvg libtiff \
  libwebp openexr openjpeg2 libcanberra libpipewire libpulse
```

The compiler must support C++23. `glib2` supplies `libgio-2.0` and
`gio-2.0.pc`. `shaderc` supplies `glslc`. The `lua` package on Arch provides
the Lua development files used by the default build. The API also accepts
Lua 5.4. Rebuild the API and its consumers together when switching Lua ABIs.
[GLib package files](https://archlinux.org/packages/core/x86_64/glib2/files/)
· [Shaderc package](https://archlinux.org/packages/extra/x86_64/shaderc/)

Appearance uses `tomlplusplus` to preserve Starship prompt settings when
exporting a palette.

Check that the build tools can find GIO and the shader compiler.

```sh
pkg-config --modversion gio-2.0
glslc --version
```

### Install the Cava analyzer library

Plainroot Audio requires the Cava analyzer headers and library, version
0.10.6 or later. Arch's `cava` package contains the command-line visualizer.
The community-maintained AUR package `libcava` supplies the development
library. Check for an existing analyzer first. Meson checks `cava.pc` and
falls back to `libcava.pc`. For a library in a custom prefix, add its
`lib/pkgconfig` directory to `PKG_CONFIG_PATH` and make its shared library
available to the runtime loader.
[Arch `cava` package files](https://archlinux.org/packages/extra/x86_64/cava/files/)
· [AUR `libcava` build recipe](https://raw.githubusercontent.com/archlinux/aur/libcava/PKGBUILD)

```sh
if pkg-config --atleast-version=0.10.6 cava; then
  pkg-config --modversion cava
else
  pkg-config --atleast-version=0.10.6 libcava && pkg-config --modversion libcava
fi
```

If the check fails, download and review the AUR `PKGBUILD` and accompanying
files. Build as your regular user, then rerun the check.

```sh
git clone https://aur.archlinux.org/libcava.git
# Review the package files before running makepkg.
(cd libcava && makepkg --syncdeps --install)
```

## Install Arch runtime dependencies

Run the graphical examples from a terminal in an active Wayland session.
Install a Vulkan driver for the GPU running your Wayland session. Use the
matching command if you need to install the Mesa driver for AMD or Intel.
For other GPUs, check the Arch Vulkan setup guide.

| GPU | Install command |
| --- | --- |
| AMD | `sudo pacman -S --needed vulkan-radeon` |
| Intel | `sudo pacman -S --needed vulkan-intel` |

[Arch Vulkan setup](https://wiki.archlinux.org/title/Vulkan)
· [AMD driver package](https://archlinux.org/packages/extra/x86_64/vulkan-radeon/)
· [Intel driver package](https://archlinux.org/packages/extra/x86_64/vulkan-intel/)

Install the diagnostic tools, desktop settings schemas, and fonts. Run
`vulkaninfo --summary` to check that Vulkan detects your GPU. Add Hyprland
and WezTerm if you will use nested debugging. A Hyprland host is required
for the device profiles and special-workspace options.
[Desktop debug workflow](https://github.com/LineageWorks/plainroot-desktop#tasks)

```sh
sudo pacman -S --needed vulkan-tools gsettings-desktop-schemas noto-fonts
sudo pacman -S --needed hyprland wezterm  # Nested debug sessions
vulkaninfo --summary
```

For emoji characters in Plainroot text, install the optional system font.
The staged applications use it as a glyph fallback.

```sh
sudo pacman -S --needed noto-fonts-emoji
```

[Arch emoji font package](https://archlinux.org/packages/extra/any/noto-fonts-emoji/)

For audio-reactive wallpaper, the visualizer, and volume controls on a
PipeWire desktop, use its running audio session. For a host you're setting up
with PipeWire and WirePlumber, install the following packages and check the
session with `wpctl status`. The `pipewire-pulse` package supplies the
PulseAudio-compatible service that the volume controls use.

```sh
sudo pacman -S --needed pipewire pipewire-audio wireplumber pipewire-pulse
```

For portal-backed file dialogs, use `xdg-desktop-portal` with your host
desktop's backend. Install the following packages if you need a GTK file
chooser fallback. Plainroot's own staged FileChooser routing is opt-in.
[Arch portal backend support](https://wiki.archlinux.org/title/XDG_Desktop_Portal)

```sh
sudo pacman -S --needed xdg-desktop-portal xdg-desktop-portal-gtk
```

Install optional runtime tools for the features you want to exercise.

| Feature | Arch packages |
| --- | --- |
| SSHFS mounts managed by Networkd | `sshfs` and `fuse3` |
| Auth and IDE credential storage | A running Secret Service provider such as `gnome-keyring` |
| Debug screenshots and recordings | `grim` and `wf-recorder` |
| Test notifications with `notify-send` | `libnotify` |

For example, install the debug capture tools with
`sudo pacman -S --needed grim wf-recorder`. Live SSHFS mounts also need
an available `/dev/fuse` and a host session allowed to mount through
`fusermount3`.
[Arch `sshfs` package](https://archlinux.org/packages/extra/x86_64/sshfs/)
· [Arch `gnome-keyring` package](https://archlinux.org/packages/extra/x86_64/gnome-keyring/)

For localized sessions, enable the desired `UTF-8` entries in
`/etc/locale.gen`, run `sudo locale-gen`, and verify with `locale -a`.
The launchers map `en`, `de`, `ru`, `ar`, and `he` to `en_US`, `de_DE`,
`ru_RU`, `ar_EG`, and `he_IL`. `system` uses the session locale.
You can check which installed fonts Fontconfig selects for Arabic and Hebrew
with `fc-match 'sans:lang=ar'` and `fc-match 'sans:lang=he'`.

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

## Generate the API reference

Use the [code documentation skill](plainroot-skills/skills/plainroot-code-documentation/SKILL.md)
when writing or reviewing source comments for the generated reference.

Run the documentation recipe from the umbrella checkout after initializing the
first-party submodules. It uses Git, Python 3, and Doxygen. On
Arch Linux, the `doxygen` package supplies the generator. The reference builds
directly from source and does not require a configured Meson tree or a desktop
session. The configuration was verified with Doxygen 1.18.0.

```sh
just docs
just docs --internal
```

Open `build-docs/api/html/index.html` to browse the native API headers. The
machine-readable reference starts at `build-docs/api/xml/index.xml`. The
maintainer command writes the same formats under `build-docs/internal/` and
adds tracked C and C++ implementation sources, examples, and tests, including
private members and file-local functions. It also indexes the shared headers
under `detail/`. The public edition's runtime guide points to D-Bus, CLI, and
Lua contracts in their native formats.

Both editions read the current working copies of tracked files in this
checkout and its initialized submodules. Generate from a clean checkout at
the intended revision for release documentation. Third-party directories,
untracked sibling projects, build outputs, and local configuration are outside
the generated reference.

## Build another workspace project

Consumers, Extra Consumers, Dev Tools, Games, and Agent Memory own their
own run and stage recipes. Build or stage them from their own directories.

- **Consumers and Extra Consumers.** Calculator needs `libqalculate` and
  Terminal needs `libghostty-vt` 1.0.2 or later. Install both with
  `sudo pacman -S --needed libqalculate libghostty-vt`. Verify them with
  `pkg-config --atleast-version=4.0.0 libqalculate` and
  `pkg-config --atleast-version=1.0.2 libghostty-vt`. For a custom Terminal
  dependency build, see its README for a user-owned prefix and static package.
  [Arch libqalculate package](https://archlinux.org/packages/extra/x86_64/libqalculate/)
  · [Arch libghostty-vt package](https://archlinux.org/packages/extra/x86_64/libghostty-vt/)
  · [Consumers](https://github.com/LineageWorks/plainroot-desktop-consumers)
  · [Terminal](https://github.com/LineageWorks/plainroot-terminal#build-from-plainroot-desktop-consumers)
  · [Extra Consumers](https://github.com/LineageWorks/plainroot-desktop-consumers-extra)
- **Dev Tools and Agent Memory.** Install Designer's additional dependencies
  with `sudo pacman -S --needed cairo nlohmann-json`. Agent Memory only needs
  `nlohmann-json` in addition to the base toolchain. Dev Tools builds against
  the API and the Consumers Editor library. See its build options for C++
  import and debugger integrations.
  [Dev Tools](https://github.com/LineageWorks/plainroot-devtools)
  · [Agent Memory](https://github.com/LineageWorks/plainroot-agent-memory)
- **Games.** Install `unzip` with `sudo pacman -S --needed unzip` before
  running the recipes that prepare the pinned Godot editor and export
  templates. Games uses CMake and Ninja for extensions and keeps a separate
  stage.
  [Arch unzip package](https://archlinux.org/packages/extra/x86_64/unzip/)
  · [Games](https://github.com/LineageWorks/plainroot-games)

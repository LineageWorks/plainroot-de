@page plainroot_runtime Services, scripts, and applications

## Desktop integration

| Surface | Contract and entry points in the workspace |
| --- | --- |
| Settings service | `plainroot-desktop/plainroot-settingsd/README.md` covers the `org.plainroot.Settingsd` service, properties, snapshots, revision conflicts, and compatibility outputs. Native applications use `plainroot/settings/client.h`. |
| Local storage and network mounts | `plainroot-desktop/plainroot-storaged/README.md` describes `org.plainroot.Storaged1` and `org.plainroot.Networkd1`, including capabilities, operation lifecycle, and activation. The typed clients live under `plainroot/storage/`. |
| Notifications | `plainroot-desktop/plainroot-notifications/README.md` and `SPEC-COVERAGE.md` describe the freedesktop notifications implementation, placement, and supported capabilities. Toolkit consumers can use the client and body-rendering headers under `plainroot/notifications/`. |
| Shell widgets and wallpaper | `plainroot-desktop/plainroot-plugins/docs/plugin-abi.md` describes the overlay plugin ABI. Its README covers the widget host, placement editor, and visualizer. `plainroot-desktop/plainroot-wallpaperd/README.md` describes the wallpaper daemon and legacy migration. |
| Desktop CLI | `plainroot-desktop/plainroot-cli/README.md` describes the `plainroot-ctl` subcommands and formats. The CLI uses the typed clients shared by graphical applications. |
| Agent Memory | `plainroot-agent-memory/docs/protocol-v1.md` specifies the JSON socket protocol independently of the private C++ implementation. `plainroot-agent-memory/README.md` describes the supported CLI. |

## Lua interfaces

The LuaLS declarations in `plainroot-desktop/lua-stubs/` cover Config, Toolkit
Lua, Canvas Lua, Validation, and app configuration data. The adjacent README
explains how to load the declarations in an editor. They describe the Lua
surface while the generated native API reference covers embedding and host
callbacks. The Graph Lua, Canvas Lua, and Toolkit repositories also keep
runnable examples alongside their libraries.

## Executables and project guides

| Project root | Entry points and maintenance references |
| --- | --- |
| `plainroot-api/` | Shared C and C++ libraries, their packages, examples, and component tests. |
| `plainroot-desktop/` | Desktop services and native system applications, including About, Appearance, File Chooser, Launcher, Panel, and System Monitor. Use the desktop README for staging and session startup. |
| `plainroot-desktop-consumers/` | Calculator, Editor, File Manager, RSS, and Terminal. Each component README covers launch, configuration, and application-specific integration. |
| `plainroot-desktop-consumers-extra/` | Billiards and its build and run recipes. |
| `plainroot-devtools/` | IDE, Modeler, and Designer. Review each owning project for document formats and application workflows. |
| `plainroot-games/` | Games, Godot integration, score tables, and the headless simulation. `docs/godot-integration.md` covers the game integration, and `CapitalismGameCore/README.md` describes the runner's JSON Lines mode and save files. |
| `plainroot-scripts/` | Shared development entry points and options documented in the repository README and script help. |
| `plainroot-art/` and `plainroot-skills/` | Asset integration and contributor workflows described by their own project guides. |

Application internals, test fixtures, and example programs can be browsed in
the maintainer edition. Runtime protocols and scripting contracts retain their
own versioning and source formats.

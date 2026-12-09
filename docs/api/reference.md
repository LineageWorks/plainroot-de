# PlainrootDE API reference

Use the @ref plainroot_component_catalog to find the header for a component. The
Files and Classes indexes expose declarations and source links, and search can
find a function, type, or constant by name. The @ref plainroot_runtime page
locates IPC contracts, configuration APIs, and application entry points.

## Choosing an interface

| Task | Where to start |
| --- | --- |
| Build an application or window | `plainroot-toolkit` owns the app loop, windows, dialogs, shortcut routing, and rendering integration. `plainroot-ui` supplies the widget tree, layout, input, themes, and accessibility. |
| Integrate with Wayland surfaces or outputs | `plainroot-wayland` exposes display dispatch and compositor capabilities, input, and surface lifecycle. |
| Draw or measure content | `plainroot-render` defines the command and text APIs. `plainroot-gfx-vulkan` executes commands and manages Vulkan resources. `plainroot-image` decodes file-backed pixels. |
| Capture or visualize audio | `plainroot-audio` captures PipeWire snapshots and optionally analyzes spectra. `plainroot-audio-visualizer` derives visual data from those snapshots. Graph and Canvas libraries supply rendering data and declarative content. |
| Work with files, paths, and streams | `plainroot-core` supplies synchronous and asynchronous primitives. Toolkit file adapters provide navigation, bookmarks, previews, and thumbnails. `plainroot-storage` and its clients expose storage and network services. |
| Load preferences or bind input state | `plainroot-config` handles Lua configuration and schema validation. `plainroot-state` connects typed model and form data. `plainroot-validation` provides issue reports and typed parsers. Use `plainroot-settings-client` for persisted session-wide settings. |
| Connect to other services | `plainroot-net` handles transfers. `plainroot-auth` handles account profiles and credentials. `plainroot-notifications` sends and manages desktop notifications. `plainroot-system-info` collects system samples. |
| Present locale-aware content | Use `plainroot-i18n` for catalogs and locale metadata, and Render and UI for shaping and bidirectional text. Applications own their message catalogs. |
| Reuse an application or game library | The component index includes Editor's document model, Appearance operations, the widget host client, score tables, and the headless simulation API. |

## Reading the native reference

Headers and package metadata are maintained in each component. Match the
component version to the checkout used to generate the reference. An API's
`_v1` names describe an ABI revision independently of the component's release.
Use each structure's initializer or apply the documented `struct_size` and
version requirements before passing it across the ABI.

Treat release functions, buffer sizes, callback threading, and borrowed
lifetimes as part of each API's contract. Creation and destruction typically
form a pair. A borrowed pointer can be tied to a snapshot, a handle, or one
callback invocation. Copy borrowed data before retaining it beyond that
lifetime. When APIs return status codes, check the status before using their
outputs. Some libraries also accept a caller-owned error buffer.

A header can expose experimental or build-dependent facilities. Check the
owning component's build options and package metadata before depending on one.
The maintainer build also exposes implementation declarations for navigation.

## Maintaining the reference

Add `@file` to a new interface header and use Doxygen comments at the declaration
that owns each contract. Describe ownership, lifetime, size units, accepted
sentinels, callback execution context, and failure behavior when they matter.
Use `@param[in]`, `@param[out]`, `@return`, and `@retval` where they clarify the
contract. Link lifecycle pairs with `@see`. Keep implementation explanations
with their implementation and avoid importing backend details into a public
contract. Run `just docs` after changing a documented interface.

# PlainrootDE Workspace

This repository is the umbrella for the independently versioned PlainrootDE
projects. Project repositories remain separate Git submodules with their own
history, build trees, and `Justfile`s. The umbrella records the checked-out
commit for each project and provides the shared workspace documentation.

## Projects

| Path | Purpose |
| --- | --- |
| `plainroot-api/` | Reusable Plainroot libraries and APIs |
| `plainroot-art/` | Artwork, wallpapers, branding, and asset collections |
| `plainroot-desktop/` | Desktop services and system applications |
| `plainroot-desktop-consumers/` | Calculator, Editor, File Manager, RSS, and Terminal |
| `plainroot-desktop-consumers-extra/` | Billiards and extra consumer projects |
| `plainroot-devtools/` | Developer tools |
| `plainroot-games/` | Games and game experiments |
| `plainroot-scripts/` | Shared development scripts |
| `plainroot-skills/` | Shared agent skills |
| `plainroot-agent-memory/` | Project-scoped agent memory tooling and records |

## Clone and update

Clone the umbrella and its projects with:

```sh
git clone --recurse-submodules https://github.com/LineageWorks/plainroot-de.git
```

For an existing checkout, initialize or synchronize the pinned project commits
with:

```sh
just init
```

Each project is versioned independently. Commit and push changes from that
project first, then commit the updated submodule pointer in this umbrella.

## License

The workspace scripts, build files, and accompanying workspace documentation are
licensed under the [MIT License](LICENSE). Each component retains its own license.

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

## Umbrella releases

Each project releases on its own schedule and maintains its own versions and
changelog. The workspace, API, Desktop, Consumers, Extra Consumers, Dev Tools,
and Games record their aggregate versions in `VERSION` and their milestone
highlights in `CHANGELOG.md`. Each starts at `0.1.0` and marks its integration
milestones with annotated Git tags such as `v0.1.0`. A milestone records the
exact revisions that were verified together.

Before tagging an umbrella milestone, review its branch and verify its staged
build. Publish the required component commits through their owning repositories
and publish the umbrella commit that pins them. Verify a recursive clone can
fetch every pinned revision before publishing the umbrella tag. Component
release tags can follow their own schedules.

## License

The workspace scripts, build files, and accompanying workspace documentation are
licensed under the [MIT License](LICENSE). Each component retains its own license.

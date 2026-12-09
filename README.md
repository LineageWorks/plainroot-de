# PlainrootDE Workspace

This repository is the umbrella for the independently versioned PlainrootDE
projects. Project repositories remain separate Git submodules with their own
history, build trees, and `Justfile`s. The umbrella records the checked-out
commit for each project and provides the shared workspace documentation.

**PlainrootDE is in early development and has no official installation route.**
For Arch Linux dependencies and local staged and nested debug sessions, see
the [development guide](DEVELOPMENT.md).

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

## API reference

Run `just docs` from this checkout to generate browsable HTML and
machine-readable XML from the component headers. See the prerequisites and
maintainer edition in the [development guide](DEVELOPMENT.md#generate-the-api-reference).

## Umbrella releases

Each component owns its release schedule, versions, tags, and changelog. It can
publish as soon as its own release checks pass. Components keep their own
version numbers when an umbrella advances.

The workspace, API, Desktop, Consumers, Extra Consumers, Dev Tools, and Games
each start at `0.1.0`. Each umbrella records its version in `VERSION`, summarizes
what was verified together in `CHANGELOG.md`, and marks the milestone commit
with an annotated tag such as `v0.1.0`. Each umbrella advances when its own
integration milestone is ready. A workspace milestone records the exact
umbrella revisions it pins.

To publish an umbrella milestone, review its candidate branch and verify the
staged build. Publish the pinned commits through their owning repositories,
then publish the umbrella commit that pins them. A pinned commit may be fetched
through an owning repository's branch or tag. From a clean checkout, verify
that a recursive clone can fetch every pin before publishing the milestone tag.
Recheck the [development guide](DEVELOPMENT.md) against those pins. Verify the
documented Arch dependencies and a staged and nested debug session.

## License

The workspace scripts, build files, and accompanying workspace documentation are
licensed under the [MIT License](LICENSE). Each component retains its own license.

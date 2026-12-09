default:
    @just --list

# Initialize the pinned project checkouts.
init:
    git submodule sync --recursive
    git submodule update --init --recursive

# Show umbrella and nested project working-tree state.
status:
    git status --short --branch
    git submodule foreach --recursive 'git status --short --branch'

# Generate the HTML and XML API reference. Pass --internal for implementation sources.
docs *args:
    python3 docs/api/build.py {{args}}

# Push only the umbrella commit; project repositories are pushed separately.
push:
    git push origin HEAD

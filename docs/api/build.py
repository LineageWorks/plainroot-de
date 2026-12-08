#!/usr/bin/env python3
"""Generate the PlainrootDE HTML and XML reference from tracked sources."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
HEADERS = {".h", ".hh", ".hpp", ".hxx"}
NATIVE = HEADERS | {".c", ".cc", ".cpp", ".cxx", ".inl", ".ipp"}
VENDORED = {"third_party", "third-party", "vendor", "vendored"}
ANNOTATIONS = re.compile(
    r"^\s*#\s*define\s+(PLAINROOT_\w+_API)\s+(?:__attribute__|__declspec)",
    re.MULTILINE,
)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def tracked_paths():
    missing = []
    for line in git("submodule", "status", "--recursive").decode().splitlines():
        if line.startswith("-"):
            path = Path(line.split(maxsplit=1)[1])
            if not VENDORED.intersection(path.parts):
                missing.append(str(path))
    if missing:
        raise ValueError("Initialize the first-party submodules with just init: " + ", ".join(missing))

    files = git("ls-files", "--recurse-submodules", "-z").split(b"\0")
    return sorted({Path(os.fsdecode(name)) for name in files if name})


def is_api_header(path):
    return (
        path.suffix in HEADERS
        and "include" in path.parts
        and "detail" not in path.parts
    )


def doxygen_value(value):
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def generate_catalog(path, sources, api_headers, tracked):
    # Each build manifest identifies a component even when it lives directly in an aggregate.
    components = {
        item.parent for item in tracked
        if item.name == "project.godot"
        or (
            item.name in {"meson.build", "CMakeLists.txt"}
            and item.parent / "README.md" in tracked
        )
    }
    grouped = {}
    for source in sources:
        owner = next((parent for parent in source.parents if parent in components), source.parent)
        grouped.setdefault(owner, []).append(source)

    sections = ["/** @page plainroot_component_catalog Component and header index\n"]
    for owner, files in sorted(grouped.items()):
        headers = [item for item in files if item in api_headers]
        sections.append(f"## {owner.name or 'PlainrootDE workspace'}\n\n")
        sections.append(f"Workspace path `{owner}`.\n\n")
        if owner / "README.md" in tracked:
            sections.append(f"Component guide `{owner / 'README.md'}`.\n\n")
        for header in headers:
            include = header.relative_to(include_root(header))
            sections.append(f'- @ref {include} "{include}"\n')
        if len(files) > len(headers):
            sections.append(
                f"\nAdditional native source files in the file index: {len(files) - len(headers)}.\n"
            )
        sections.append("\n")
    sections.append("*/\n")
    path.write_text("".join(sections), encoding="utf-8")


def include_root(header):
    return Path(*header.parts[:header.parts.index("include") + 1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--internal", action="store_true",
        help="Include implementation sources and private members",
    )
    args = parser.parse_args()
    doxygen = shutil.which("doxygen")
    if doxygen is None:
        parser.error("Doxygen is required. Install it or add its executable to PATH.")

    tracked = tracked_paths()
    native = [
        path for path in tracked
        if path.suffix in NATIVE
        and not VENDORED.intersection(path.parts)
        and not (ROOT / path).is_symlink()
    ]
    headers = {path for path in native if is_api_header(path)}
    if not headers:
        raise ValueError("No first-party API headers found in the workspace")
    sources = sorted(native if args.internal else headers)
    missing = [str(path) for path in sources if not (ROOT / path).is_file()]
    if missing:
        raise ValueError("Restore missing documentation inputs: " + ", ".join(missing))

    edition = "internal" if args.internal else "api"
    output = ROOT / "build-docs" / edition
    output.mkdir(parents=True, exist_ok=True)
    catalog = output / "components.dox"
    generate_catalog(catalog, sources, headers, set(tracked))

    exports = set()
    for header in headers:
        exports.update(ANNOTATIONS.findall((ROOT / header).read_text(encoding="utf-8")))
    # Preserve the C++ fixed-width enum declaration while removing visibility attributes.
    predefined = ["__cplusplus", "PLAINROOT_VALIDATION_ENUM(name)=enum name : int32_t"]
    if args.internal:
        predefined.append("PLAINROOT_EDITOR_LARGE_DOCUMENTS_ENABLED=1")
    predefined.extend(f"{name}=" for name in sorted(exports))
    config = (ROOT / "docs/api/Doxyfile").read_text(encoding="utf-8")
    config += f"\nOUTPUT_DIRECTORY = {doxygen_value(output)}\n"
    config += f"PROJECT_NUMBER = {doxygen_value((ROOT / 'VERSION').read_text().strip())}\n"
    config += "INPUT = " + " \\\n    ".join(map(doxygen_value, [
        "docs/api/reference.md", "docs/api/runtime.md", catalog.relative_to(ROOT), *sources,
    ])) + "\n"
    config += "PREDEFINED = " + " ".join(map(doxygen_value, predefined)) + "\n"
    roots = " ".join(map(doxygen_value, sorted({include_root(path) for path in headers})))
    config += f"INCLUDE_PATH = {roots}\nSTRIP_FROM_INC_PATH = {roots}\n"
    if args.internal:
        config += "PROJECT_NAME = PlainrootDE Maintainer Reference\n"
        config += "EXTRACT_PRIVATE = YES\nEXTRACT_STATIC = YES\nEXTRACT_LOCAL_CLASSES = YES\n"
    subprocess.run([doxygen, "-"], input=config, text=True, cwd=ROOT, check=True)
    print(f"{len(headers)} interface headers in {len(sources)} native inputs")
    print(output / "html/index.html")
    print(output / "xml/index.xml")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))

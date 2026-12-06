#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Fail when a tracked source file does not state its own licence.

A source file passes when one of these holds:
  1. an `SPDX-License-Identifier` sits in its first lines (inline header);
  2. a `<file>.license` sidecar is tracked beside it;
  3. its path matches a line of scripts/license-header-allowlist.txt.
A blanket `REUSE.toml` annotation does NOT count: `reuse lint` already accepts that, this check exists to catch the fallback.

Allowlist line: `category | path pattern | one-line reason`. `*` stays inside one folder, `**` crosses folders.
Usage: python3 scripts/license-header-check.py [--root DIR] [--by-folder]
"""

from __future__ import annotations

import argparse
import collections
import os
import re
import subprocess
import sys
from pathlib import Path

HEADER_LINES = 30
SOURCE_EXTENSIONS = {
    ".ts", ".tsx", ".js", ".mjs", ".cjs", ".py", ".go", ".sh", ".ps1", ".cs", ".kt", ".kts", ".java", ".dart",
    ".swift", ".h", ".m", ".sql", ".css", ".html", ".yml", ".yaml", ".xaml", ".prisma", ".bat",
    ".jsx", ".scss", ".vue", ".gradle", ".c", ".cpp", ".rs", ".graphql", ".ftl", ".tf", ".rb", ".php", ".lua", ".bash", ".zsh",
    # markup and config formats that can carry a comment; .json cannot, so it stays out (REUSE.toml covers it)
    ".xml", ".xcconfig", ".properties", ".plist", ".storyboard", ".pbxproj", ".xcscheme", ".xcworkspacedata", ".xcsettings",
    ".toml", ".csproj", ".props",
}
SOURCE_NAMES = {"Dockerfile", "Containerfile", "Makefile", "dxos", "gradlew"}
MAX_PATTERN_MATCHES = 100  # an allowlist line that covers more tracked files than this is a blanket, not an exception
STATES_LICENSE = re.compile(rb"SPDX-License-" rb"Identifier:[ \t]*[A-Za-z0-9]")  # split so reuse does not read it as a tag
CATEGORIES = {"binary", "generated", "data", "lockfile", "third-party", "origin-unknown"}


def tracked_files(root: Path) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True).stdout
    return [p for p in out.decode("utf-8").split("\0") if p and (root / p).is_file()]


def is_source(path: str) -> bool:
    name = os.path.basename(path)
    return name in SOURCE_NAMES or name.startswith("Dockerfile.") or os.path.splitext(name)[1].lower() in SOURCE_EXTENSIONS


def glob_to_regex(pattern: str) -> re.Pattern[str]:
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return re.compile(out + r"\Z")


def load_allowlist(path: Path) -> list[tuple[str, re.Pattern[str], str]]:
    rules = []
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|", 2)]
        if len(parts) != 3 or not all(parts) or parts[0] not in CATEGORIES:
            raise SystemExit(f"{path}:{number}: expected `category | pattern | reason`, category one of {sorted(CATEGORIES)}")
        first = parts[1].split("/", 1)[0]
        if "/" in parts[1] and "*" in first or parts[1] in ("*", "**"):
            raise SystemExit(f"{path}:{number}: pattern `{parts[1]}` must start with a literal folder name, not a wildcard")
        rules.append((parts[0], glob_to_regex(parts[1]), parts[1]))
    return rules


def has_inline_header(path: Path) -> bool:
    with path.open("rb") as handle:
        head = b"".join(handle.readline() for _ in range(HEADER_LINES))
    return STATES_LICENSE.search(head) is not None


def has_sidecar(root: Path, path: str, tracked: set[str]) -> bool:
    return path + ".license" in tracked and STATES_LICENSE.search((root / (path + ".license")).read_bytes()) is not None


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--allowlist", type=Path, default=None)
    parser.add_argument("--by-folder", action="store_true", help="also print the class counts per top-level folder")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    rules = load_allowlist(args.allowlist or root / "scripts" / "license-header-allowlist.txt")
    files = tracked_files(root)
    tracked = set(files)
    for category, regex, pattern in rules:
        hits = sum(1 for f in files if regex.match(f))
        if hits > MAX_PATTERN_MATCHES:
            raise SystemExit(f"allowlist pattern `{pattern}` matches {hits} tracked files (limit {MAX_PATTERN_MATCHES}); name a narrower path")

    classes: collections.Counter[str] = collections.Counter()
    folders: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    violations: list[str] = []
    used = set()
    for path in files:
        top = path.split("/", 1)[0] if "/" in path else "(root)"
        if path.endswith(".license"):
            klass = "sidecar-file"
        elif has_inline_header(root / path):
            klass = "inline"
        elif has_sidecar(root, path, tracked):
            klass = "sidecar"
        elif not is_source(path):
            klass = "other-not-source"
        else:
            match = next((rule for rule in rules if rule[1].match(path)), None)
            if match:
                klass, _ = "allowlisted:" + match[0], used.add(match[2])
            else:
                klass = "VIOLATION"
                violations.append(path)
        classes[klass] += 1
        folders[top][klass] += 1

    for pattern in sorted({r[2] for r in rules} - used):
        print(f"warning: allowlist pattern matches no unlicensed source file: {pattern}", file=sys.stderr)
    if violations:
        print("Source files without an inline SPDX header, a .license sidecar or an allowlist entry:")
        for path in violations:
            print(f"  {path}")
    print(f"tracked files: {len(files)}")
    for klass, count in sorted(classes.items()):
        print(f"  {klass}: {count}")
    if args.by_folder:
        for top in sorted(folders):
            print(f"{top}: " + ", ".join(f"{k}={v}" for k, v in sorted(folders[top].items())))
    print("FAIL" if violations else "OK")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

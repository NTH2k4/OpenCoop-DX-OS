#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Fail when a direct dependency of a manifest is not named in a table row of DEPENDENCIES.md.

Reads the direct dependencies of: package.json (npm), requirements*.txt (Python), go.mod (Go, `// indirect`
lines skipped), pubspec.yaml (Flutter) and *.csproj (.NET PackageReference). Transitive packages are not
checked. Test fixtures and the builder replay samples are skipped on purpose: they are not shipped.

shortcut: a name counts as covered when it appears anywhere in a table row (case-insensitive, whole word),
not in the row of the right project; upgrade to a per-section check if two projects start to diverge.

Usage: check-dependencies-doc.py [repo-root] [dependencies-doc]
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "build", "bin", "obj", ".dart_tool"}
SKIP_PARTS = ("tests/fixtures", "builder/replay")


def files(root, pattern):
    for path in sorted(root.rglob(pattern)):
        rel = path.relative_to(root).as_posix()
        if SKIP_DIRS & set(path.relative_to(root).parts) or any(s in rel for s in SKIP_PARTS):
            continue
        yield path, rel


def npm(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return [*data.get("dependencies", {}), *data.get("devDependencies", {})]


def python(path):
    names = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)", line.split("#")[0])
        if match:
            names.append(match.group(1))
    return names


def golang(path):
    names = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if "// indirect" in line:
            continue
        match = re.match(r"\s*(?:require\s+)?([\w.-]+\.[a-z]+/[\w./-]+)\s+v\d", line)
        if match:
            names.append(re.sub(r"/v\d+$", "", match.group(1)).removeprefix("github.com/"))
    return names


def pubspec(path):
    names, active = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.match(r"\S", line):
            active = line.startswith(("dependencies:", "dev_dependencies:"))
        elif active and (match := re.match(r"  ([a-z_0-9]+):", line)):
            names.append(match.group(1))
    return names


def csproj(path):
    return re.findall(r'<PackageReference\s+Include="([^"]+)"', path.read_text(encoding="utf-8"))


SOURCES = [("package.json", npm), ("requirements*.txt", python), ("go.mod", golang), ("pubspec.yaml", pubspec), ("*.csproj", csproj)]


def covered(name, rows):
    forms = {name.lower(), name.lower().replace("-", "_"), name.lower().replace("_", "-")}
    return any(re.search(r"(?<![\w-])" + re.escape(f) + r"(?![\w-])", rows) for f in forms)


def missing(root, doc):
    rows = "\n".join(l for l in doc.read_text(encoding="utf-8").lower().splitlines() if l.lstrip().startswith("|"))
    found = {}
    for pattern, reader in SOURCES:
        for path, rel in files(root, pattern):
            for name in reader(path):
                if not covered(name, rows):
                    found.setdefault(name, []).append(rel)
    return found


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    doc = Path(sys.argv[2]) if len(sys.argv) > 2 else root / "DEPENDENCIES.md"
    found = missing(root, doc)
    for name, where in sorted(found.items()):
        print(f"not in {doc.name}: {name} ({', '.join(sorted(set(where)))})")
    checked = sum(1 for p, _ in SOURCES for _ in files(root, p))
    print(f"{'FAIL' if found else 'OK'}: {len(found)} direct dependencies missing from {doc.name} ({checked} manifests read)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

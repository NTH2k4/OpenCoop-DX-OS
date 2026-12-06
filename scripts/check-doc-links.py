#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Fail when a tracked Markdown file links to a file that is not in the tree.

Usage: check-doc-links.py [ROOT]   (ROOT defaults to the repository root; it must be a git work tree)

Checks every inline link and image `[t](target)` and every reference definition `[id]: target` of each tracked *.md,
except under docs/timelines/, docs/plans/, docs/specs/ and docs/masterplan/ (history, written as it was). Fenced code
blocks and inline code are skipped. http(s), mailto and other URL schemes are not fetched; a `#anchor` alone is
accepted, and for `file#anchor` only the file is checked (the anchor is not). Prints `file:line: target` per
broken link and exits 1.
"""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

SKIP = ("docs/timelines/", "docs/plans/", "docs/specs/", "docs/masterplan/")
INLINE = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*(<[^>]*>|[^\s)]*)")
REFDEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)")
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def targets(text):
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        m = re.match(r"\s*(`{3,}|~{3,})", line)
        if m:
            if fence is None:
                fence = m.group(1)[0]
            elif m.group(1)[0] == fence:
                fence = None
            continue
        if fence:
            continue
        plain = re.sub(r"`[^`]*`", "", line)
        for m in INLINE.finditer(plain):
            yield n, m.group(1)
        m = REFDEF.match(plain)
        if m:
            yield n, m.group(1)


def broken(root):
    files = subprocess.run(["git", "-C", str(root), "ls-files", "*.md"], capture_output=True, text=True, check=True).stdout.splitlines()
    for rel in files:
        if rel.startswith(SKIP) or not (root / rel).is_file():
            continue
        for n, raw in targets((root / rel).read_text(encoding="utf-8", errors="replace")):
            t = raw.strip("<>")
            if not t or t.startswith("#") or SCHEME.match(t) or t.startswith("//"):
                continue
            path = unquote(re.split(r"[#?]", t, maxsplit=1)[0])
            base = root if path.startswith("/") else (root / rel).parent
            if not (base / path.lstrip("/")).exists():
                yield f"{rel}:{n}: {raw}"


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1]
    bad = list(broken(root))
    if bad:
        print("\n".join(bad))
    print(f"check-doc-links: {len(bad)} broken link(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

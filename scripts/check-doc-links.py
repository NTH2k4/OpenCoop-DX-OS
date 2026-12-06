#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Fail when a tracked Markdown file links to a path that is not in the git tree.

Usage: check-doc-links.py [ROOT]   (ROOT defaults to the repository root; it must be a git work tree)

Checks, in every tracked *.md except under docs/timelines/, docs/plans/, docs/specs/ and docs/masterplan/ (history, written
as it was): inline links and images `[t](target)` (text and target may span lines; a target may contain balanced
parentheses), reference definitions `[id]: target`, and the `href` and `src` attributes of HTML written inside Markdown.
Fenced code blocks and inline code are skipped. A target exists when it is a tracked file or a folder holding tracked files
(`git ls-files`, so an untracked local file, or a wrong-case name on a case-insensitive disk, is reported). http(s), mailto
and other URL schemes are not fetched; `#anchor` alone is accepted and for `file#anchor` only the file is checked, not the
anchor. Prints `file:line: target` per broken link and exits 1.
"""
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

SKIP = ("docs/timelines/", "docs/plans/", "docs/specs/", "docs/masterplan/")
REFDEF = re.compile(r"^ {0,3}\[[^\]]+\]:[ \t]*(<[^>\n]*>|\S+)", re.M)
HTML_ATTR = re.compile(r"""\b(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def blank(text):
    return re.sub(r"[^\n]", " ", text)


def strip_code(text):
    """Blank fenced blocks and inline code, keeping every newline so offsets still give line numbers."""
    out, fence = [], None  # fence = (char, length) of the opening line
    for line in text.splitlines(keepends=True):
        m = re.match(r" {0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\r\n"))
        if fence is None and m:
            fence = (m.group(1)[0], len(m.group(1)))
            out.append(blank(line))
        elif fence is not None:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] and not m.group(2).strip():
                fence = None
            out.append(blank(line))
        else:
            out.append(line)
    return re.sub(r"(`+)(?:(?!\1).)+?\1", lambda m: blank(m.group(0)), "".join(out), flags=re.S)


def inline_targets(text):
    """Yield (offset, target) for every `](target` where the destination may hold balanced parentheses."""
    for m in re.finditer(r"\]\(", text):
        i = m.end()
        while i < len(text) and text[i] in " \t\r\n":
            i += 1
        if i < len(text) and text[i] == "<":
            j = text.find(">", i)
            if j != -1:
                yield i, text[i + 1:j]
            continue
        depth, j = 0, i
        while j < len(text) and not text[j].isspace():
            if text[j] == "(":
                depth += 1
            elif text[j] == ")":
                if depth == 0:
                    break
                depth -= 1
            j += 1
        yield i, text[i:j]


def targets(text):
    text = strip_code(text)
    found = [(o, t) for o, t in inline_targets(text)]
    found += [(m.start(1), m.group(1).strip("<>")) for m in REFDEF.finditer(text)]
    found += [(m.start(), m.group(1) if m.group(1) is not None else m.group(2)) for m in HTML_ATTR.finditer(text)]
    for off, t in sorted(found):
        yield text.count("\n", 0, off) + 1, t


def exists(tracked, folders, rel):
    return rel in tracked or rel.rstrip("/") in folders


def broken(root):
    files = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0")
    tracked = {f for f in files if f}
    folders = {d for f in tracked for d in (str(p) for p in Path(f).parents) if d != "."}
    for rel in sorted(f for f in tracked if f.endswith(".md") and not f.startswith(SKIP)):
        path = root / rel
        if not path.is_file():
            continue
        for n, raw in targets(path.read_text(encoding="utf-8", errors="replace")):
            t = raw.strip()
            if not t or t.startswith("#") or SCHEME.match(t) or t.startswith("//"):
                continue
            target = unquote(re.split(r"[#?]", t, maxsplit=1)[0])
            if not target:
                continue
            joined = target.lstrip("/") if target.startswith("/") else posixpath.join(posixpath.dirname(rel), target)
            norm = posixpath.normpath(joined)
            if norm == ".." or norm.startswith("../") or not (norm == "." or exists(tracked, folders, norm)):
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

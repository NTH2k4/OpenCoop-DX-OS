# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Pins scripts/check-doc-links.py: green on the repo, red on a missing target, blind to history folders and code blocks."""
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "check-doc-links.py"


def run(root):
    return subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True)


def tree(tmp_path, files):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    for rel, text in files.items():
        f = tmp_path / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
    subprocess.run(["git", "-C", str(tmp_path), "add", "-A"], check=True)
    return tmp_path


def test_repository_has_no_broken_link():
    r = run(REPO)
    assert r.returncode == 0, r.stdout


def test_reports_a_missing_file_with_its_line(tmp_path):
    root = tree(tmp_path, {"README.md": "ok\n[a](docs/a.md) [b](docs/missing.md#x)\n![i](img/none.png)\n", "docs/a.md": "x"})
    r = run(root)
    assert r.returncode == 1
    assert "README.md:2: docs/missing.md#x" in r.stdout
    assert "README.md:3: img/none.png" in r.stdout
    assert "docs/a.md:" not in r.stdout


def test_skips_urls_anchors_code_and_history_folders(tmp_path):
    text = "[u](https://example.org/x) [m](mailto:a@b.c) [h](#top)\n`[c](nope.md)`\n```\n[f](nope2.md)\n```\n"
    root = tree(tmp_path, {"README.md": text, "docs/timelines/2026-01-01.md": "[x](gone.md)\n", "docs/masterplan/w/a.md": "[x](gone.md)\n"})
    r = run(root)
    assert r.returncode == 0, r.stdout


def test_resolves_relative_to_the_file_and_checks_reference_definitions(tmp_path):
    root = tree(tmp_path, {"docs/a.md": "[up](../LICENSE) [r][1]\n\n[1]: ./b.md\n", "LICENSE": "x"})
    r = run(root)
    assert r.returncode == 1
    assert "docs/a.md:3: ./b.md" in r.stdout
    assert "../LICENSE" not in r.stdout

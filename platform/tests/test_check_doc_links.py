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


def test_checks_html_href_and_src_inside_markdown(tmp_path):
    root = tree(tmp_path, {"README.md": '<a href="./gone.md">x</a>\n<img src="img/none.png" alt="y">\n<a href="https://e.org">z</a>\n'})
    r = run(root)
    assert r.returncode == 1
    assert "README.md:1: ./gone.md" in r.stdout and "README.md:2: img/none.png" in r.stdout and "e.org" not in r.stdout


def test_link_text_and_target_split_over_two_lines(tmp_path):
    root = tree(tmp_path, {"README.md": "[a long\ntext](\ngone.md)\n"})
    assert "gone.md" in run(root).stdout


def test_target_with_parentheses_is_read_whole(tmp_path):
    root = tree(tmp_path, {"README.md": "[ok](docs/a(1).md) [bad](docs/miss(1).md)\n", "docs/a(1).md": "x"})
    r = run(root)
    assert r.returncode == 1
    assert "docs/miss(1).md" in r.stdout and "a(1)" not in r.stdout


def test_four_backtick_fence_is_not_closed_by_three(tmp_path):
    root = tree(tmp_path, {"README.md": "````\n```\n[a](hidden.md)\n```\n````\n[b](shown.md)\n"})
    r = run(root)
    assert "shown.md" in r.stdout and "hidden.md" not in r.stdout


def test_untracked_file_and_wrong_case_do_not_count(tmp_path):
    root = tree(tmp_path, {"README.md": "[a](local.md) [b](docs/Real.md)\n", "docs/real.md": "x"})
    (root / "local.md").write_text("untracked")
    r = run(root)
    assert "local.md" in r.stdout and "docs/Real.md" in r.stdout

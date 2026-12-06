# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Tests for scripts/license-header-check.py: inline header and sidecar pass, a bare source file fails, the allowlist excuses it."""

from __future__ import annotations

import subprocess
from pathlib import Path

# REUSE-IgnoreStart
ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "license-header-check.py"
HEADER = "// SPDX-License-Identifier: MIT\n// SPDX-FileCopyrightText: 2026 OpenTea Developers\n"


def _run(repo: Path) -> subprocess.CompletedProcess[str]:
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    return subprocess.run(["python3", str(SCRIPT), "--root", str(repo)], capture_output=True, text=True)


def _repo(tmp_path: Path, allowlist: str = "") -> Path:
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "license-header-allowlist.txt").write_text(allowlist, encoding="utf-8")
    (tmp_path / "good.ts").write_text(HEADER + "export {};\n", encoding="utf-8")
    (tmp_path / "notes.md").write_text("not a source file\n", encoding="utf-8")
    return tmp_path


def test_clean_tree_passes(tmp_path: Path) -> None:
    result = _run(_repo(tmp_path))
    assert result.returncode == 0, result.stdout
    assert "inline: 1" in result.stdout


def test_source_without_header_fails(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    (repo / "bad.go").write_text("package bad\n", encoding="utf-8")
    result = _run(repo)
    assert result.returncode == 1
    assert "  bad.go" in result.stdout


def test_sidecar_and_allowlist_excuse_a_file(tmp_path: Path) -> None:
    repo = _repo(tmp_path, "generated | gen/*.ts | written by a generator\n")
    (repo / "side.py").write_text("print(1)\n", encoding="utf-8")
    (repo / "side.py.license").write_text("SPDX-License-Identifier: MIT\n", encoding="utf-8")
    (repo / "gen").mkdir()
    (repo / "gen" / "out.ts").write_text("export {};\n", encoding="utf-8")
    result = _run(repo)
    assert result.returncode == 0, result.stdout
    assert "allowlisted:generated: 1" in result.stdout and "sidecar: 1" in result.stdout


def test_reuse_toml_does_not_excuse_a_source_file(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    (repo / "REUSE.toml").write_text('version = 1\n[[annotations]]\npath = "**"\nSPDX-License-Identifier = "MIT"\nSPDX-FileCopyrightText = "x"\n', encoding="utf-8")
    (repo / "bare.sh").write_text("echo hi\n", encoding="utf-8")
    assert _run(repo).returncode == 1


def test_bad_allowlist_line_is_rejected(tmp_path: Path) -> None:
    result = _run(_repo(tmp_path, "nonsense | x.ts | reason\n"))
    assert result.returncode != 0


def test_identifier_without_a_value_does_not_count(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    (repo / "empty.go").write_text("// SPDX-License-Identifier:\npackage x\n", encoding="utf-8")
    result = _run(repo)
    assert result.returncode == 1 and "  empty.go" in result.stdout


def test_empty_sidecar_does_not_count(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    (repo / "side.py").write_text("print(1)\n", encoding="utf-8")
    (repo / "side.py.license").write_text("", encoding="utf-8")
    assert _run(repo).returncode == 1


def test_blanket_allowlist_patterns_are_refused(tmp_path: Path) -> None:
    for pattern in ("**", "*", "*/**", "**/*.ts", "*.ts", "**.xml"):
        sub = tmp_path / pattern.replace("*", "s").replace("/", "_")
        sub.mkdir()
        assert _run(_repo(sub, f"generated | {pattern} | hides everything\n")).returncode != 0, pattern


def test_allowlist_pattern_matching_too_many_files_is_refused(tmp_path: Path) -> None:
    repo = _repo(tmp_path, "generated | gen/** | too broad\n")
    (repo / "gen").mkdir()
    for number in range(101):
        (repo / "gen" / f"f{number}.ts").write_text("export {};\n", encoding="utf-8")
    result = _run(repo)
    assert result.returncode != 0 and "limit" in (result.stderr + result.stdout)


def test_xml_and_properties_files_are_source(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    (repo / "a.xml").write_text("<a/>\n", encoding="utf-8")
    (repo / "b.properties").write_text("k=v\n", encoding="utf-8")
    result = _run(repo)
    assert result.returncode == 1 and "  a.xml" in result.stdout and "  b.properties" in result.stdout


def test_expression_in_parentheses_counts(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    (repo / "dual.go").write_text("// SPDX-License-Identifier: (MIT OR Apache-2.0)\npackage x\n", encoding="utf-8")
    assert _run(repo).returncode == 0
# REUSE-IgnoreEnd

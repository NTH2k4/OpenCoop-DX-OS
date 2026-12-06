# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Pins scripts/check-dependencies-doc.py: green on the repo, red when a manifest names a package the doc does not."""
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "check-dependencies-doc.py"

DOC = """| Package | Version |
|---|---|
| [next](https://example.org) | 1 |
| fastapi | 0.1 |
| [jackc/pgx](https://example.org) | v5 |
| rsc.io/qr | v0.2.0 |
| go_router | 17 |
"""


def run(root, doc):
    return subprocess.run([sys.executable, str(SCRIPT), str(root), str(doc)], capture_output=True, text=True)


def tree(tmp_path, npm=("next",), py=("fastapi",), go=("github.com/jackc/pgx/v5 v5.13.0",), pub=("go_router: 17.5.0",)):
    (tmp_path / "package.json").write_text(json.dumps({"dependencies": {n: "1" for n in npm}}))
    (tmp_path / "requirements.txt").write_text("# comment\n" + "".join(f"{n}[extra]==1.0  # MIT\n" for n in py))
    (tmp_path / "go.mod").write_text("module x\nrequire (\n" + "".join(f"\t{g}\n" for g in go) + "\tgolang.org/x/text v0.41.0 // indirect\n)\n")
    (tmp_path / "pubspec.yaml").write_text("dependencies:\n  flutter:\n    sdk: flutter\n" + "".join(f"  {p}\n" for p in pub) + "dev_dependencies:\n")
    (tmp_path / "DEPENDENCIES.md").write_text(DOC + "| flutter | 3 |\n")
    return tmp_path


def test_repo_doc_names_every_direct_dependency():
    result = run(REPO, REPO / "DEPENDENCIES.md")
    assert result.returncode == 0, result.stdout


def test_synthetic_tree_agrees(tmp_path):
    root = tree(tmp_path)
    assert run(root, root / "DEPENDENCIES.md").returncode == 0


def test_missing_packages_fail_in_every_ecosystem(tmp_path):
    root = tree(tmp_path, npm=("next", "busted-npm"), py=("fastapi", "busted-py"),
                go=("github.com/jackc/pgx/v5 v5.13.0", "rsc.io/other v1.0.0"), pub=("go_router: 17.5.0", "busted_pub: 1.0.0"))
    result = run(root, root / "DEPENDENCIES.md")
    assert result.returncode == 1
    for name in ("busted-npm", "busted-py", "rsc.io/other", "busted_pub"):
        assert name in result.stdout
    assert "golang.org/x/text" not in result.stdout  # indirect packages are not checked


def test_a_name_in_prose_does_not_count(tmp_path):
    root = tree(tmp_path, npm=("next", "prose-only"))
    (root / "DEPENDENCIES.md").write_text((root / "DEPENDENCIES.md").read_text() + "\nWe also mention prose-only here.\n")
    assert "prose-only" in run(root, root / "DEPENDENCIES.md").stdout


def test_a_name_only_in_another_column_does_not_count(tmp_path):
    root = tree(tmp_path)
    (root / "DEPENDENCIES.md").write_text((root / "DEPENDENCIES.md").read_text() + "| Ollama | `ollama/ollama` | MIT | keycloak helper |\n")
    (root / "requirements-extra.txt").write_text("keycloak==1.0\n")
    result = run(root, root / "DEPENDENCIES.md")
    assert result.returncode == 1 and "keycloak" in result.stdout


def test_csproj_pyproject_and_odd_requirements_names_are_read(tmp_path):
    root = tree(tmp_path)
    (root / "App.csproj").write_text('<Project><ItemGroup><PackageReference Include="Ghost.Package" Version="1.0.0" /></ItemGroup></Project>')
    (root / "pyproject.toml").write_text('[build-system]\nrequires = ["ghost-build>=1"]\n[project]\nname = "x"\ndependencies = ["ghost-dep>=1,<2"]\n'
                                         '[project.optional-dependencies]\nextra = ["ghost-extra[binary]>=1"]\n')
    (root / "allowed-requirements.txt").write_text("ghost-allowed==1.0  # MIT\n")
    result = run(root, root / "DEPENDENCIES.md")
    assert result.returncode == 1
    for name in ("Ghost.Package", "ghost-build", "ghost-dep", "ghost-extra", "ghost-allowed"):
        assert name in result.stdout


def test_fixtures_replay_and_node_modules_are_skipped(tmp_path):
    root = tree(tmp_path)
    for skipped in ("platform/cli/tests/fixtures/x", "platform/builder/replay/y", "apps/web/node_modules/z"):
        (root / skipped).mkdir(parents=True)
        (root / skipped / "requirements.txt").write_text("not-in-the-doc==1\n")
    assert run(root, root / "DEPENDENCIES.md").returncode == 0

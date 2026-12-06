# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Every published image carries the third-party notice and the licence texts, and the release attaches an SBOM per image."""
import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"
SERVICES = ["web", "api", "postgres", "scanner", "migrate", "dataops", "agent", "telegram", "zalo", "outbox"]
CONTEXTS = [
    "apps/web", "apps/disease-api", "platform/postgres", "platform/scanner", "apps/web/prisma",
    "platform/dataops", "platform/agent", "platform/telegram", "platform/zalo", "platform/outbox",
]
LICENCE_TEXTS = ["GPL-2.0.txt", "GPL-3.0.txt", "LGPL-2.0.txt", "LGPL-2.1.txt", "LGPL-3.0.txt"]
COPY_LINE = "COPY image-notices /usr/share/doc/opencoop-dx-os/"


def workflow(name):
    return (WORKFLOWS / name).read_text(encoding="utf-8")


def matrix_contexts(name, job):
    jobs = yaml.safe_load(workflow(name))["jobs"]
    return [entry["context"].removeprefix("./") for entry in jobs[job]["strategy"]["matrix"]["include"]]


def test_the_source_folder_holds_the_notice_and_four_licence_texts():
    source = ROOT / "docker" / "image-notices"
    assert sorted(p.name for p in source.iterdir()) == ["NOTICE.md", "licenses"]
    assert sorted(p.name for p in (source / "licenses").iterdir()) == LICENCE_TEXTS
    notice = (source / "NOTICE.md").read_text(encoding="utf-8")
    headings = [line[3:].replace(",", " ").split() for line in notice.splitlines() if line.startswith("## ")]
    for service in SERVICES:
        assert any(service in words for words in headings), service
    assert "offer" not in notice.lower()  # the notice is an inventory; the project has made no written offer


def test_every_build_context_holds_a_current_copy():
    result = subprocess.run(["bash", str(ROOT / "scripts" / "image-notices-sync.sh"), "--check"], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_the_sync_script_and_all_three_workflows_name_the_same_ten_contexts():
    script = (ROOT / "scripts" / "image-notices-sync.sh").read_text(encoding="utf-8")
    listed = re.search(r"CONTEXTS=\(\n(.*?)\n\)", script, re.S).group(1).split()
    assert listed == CONTEXTS
    assert matrix_contexts("release.yml", "images") == CONTEXTS
    assert matrix_contexts("docker-publish.yml", "publish-edge") == CONTEXTS
    assert matrix_contexts("release-acceptance.yml", "build") == CONTEXTS


def test_each_dockerfile_copies_the_folder_once_into_the_stage_that_ships():
    for context in CONTEXTS:
        lines = (ROOT / context / "Dockerfile").read_text(encoding="utf-8").splitlines()
        copies = [i for i, line in enumerate(lines) if line.strip() == COPY_LINE]
        assert len(copies) == 1, context
        last_from = max(i for i, line in enumerate(lines) if line.startswith("FROM "))
        assert copies[0] > last_from, f"{context}: the COPY is not in the final stage"
        assert not any("/usr/share/doc" in line and "rm " in line for line in lines), context
        ignore = ROOT / context / ".dockerignore"
        if ignore.exists():
            assert not any(entry.strip().rstrip("/") in ("image-notices", "*") for entry in ignore.read_text().splitlines()), context


def test_the_two_publishing_workflows_put_the_directions_on_the_image_labels():
    for name in ("release.yml", "docker-publish.yml"):
        text = workflow(name)
        assert "org.opencontainers.image.description=OpenCoop DX-OS ${{ matrix.service }} image." in text, name
        assert "/usr/share/doc/opencoop-dx-os/NOTICE.md" in text and "for most images these include GPL and LGPL components" in text, name
        assert "org.opencontainers.image.documentation=https://github.com/${{ github.repository }}/blob/" in text, name
        assert "docs/olp-2026/license-compliance.md" in text, name
        assert "org.opencontainers.image.licenses" not in text.replace("# org.opencontainers.image.licenses stays", "")  # left to the action


def test_the_release_attaches_one_sbom_per_image_and_lists_each_in_sha256sums_first():
    text = workflow("release.yml")
    assert 'services=(web api postgres scanner migrate dataops agent telegram zalo outbox)' in text
    assert 'bash scripts/sbom.sh dist "${images[@]}"' in text
    assert "dist/{web,api,postgres,scanner,migrate,dataops,agent,telegram,zalo,outbox}.spdx.json" in text
    assert 'sha256sum "$s.spdx.json" >> SHA256SUMS' in text
    assert text.index('sha256sum "$s.spdx.json" >> SHA256SUMS') < text.index("gh release create")
    assert text.index("scripts/sbom.sh") > text.index("Build and push image")  # after the images are pushed
    assert "`<service>.spdx.json`" in text.replace("\\`", "`")
    # The rename of sbom.sh's output depends on its file-name transform: both must use the same one.
    sbom = (ROOT / "scripts" / "sbom.sh").read_text(encoding="utf-8")
    assert "tr '/:@' '___'" in text and "tr '/:@' '___'" in sbom
    # Every image goes to Syft with the explicit registry source (no copy is kept in the runner's Docker daemon), and the rename
    # is computed from the same string.
    assert 'images+=("registry:$prefix-$s:$VERSION")' in text
    assert "printf '%s' \"registry:$prefix-$s:$VERSION\" | tr" in text
    assert text.count("$prefix-$s:$VERSION") == 2  # only those two uses in the SBOM step
    # The disk is freed before Syft pulls the images (the publish job has no other cleanup).
    publish = text.split("\n  publish:", 1)[1]
    assert publish.index("Free Runner Disk") < publish.index("Write software bill of materials")
    assert "sudo rm -rf /usr/share/dotnet /usr/local/lib/android /opt/ghc /opt/hostedtoolcache/CodeQL" in publish


def test_release_acceptance_checks_the_files_right_after_the_images_are_loaded_or_pulled():
    steps = yaml.safe_load(workflow("release-acceptance.yml"))["jobs"]["acceptance"]["steps"]
    names = [step.get("name", "") for step in steps]
    check = names.index("Check the notice and licence texts inside every image")
    assert names[check - 1] == "Pull the published images"
    assert names.index("Load images") < names.index("Pull the published images")
    assert names.index("Write docker/.env.local with random secrets") > check
    run = steps[check]["run"]
    assert "docker create" in run and "docker cp" in run and "docker run" not in run
    assert "2.0.1" in run and "NOTICE.md" in run
    for text in LICENCE_TEXTS:
        assert f"licenses/{text}" in run

# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""Static checks of the Release Acceptance job that runs a published release from its downloaded bundle (condition 4.5)."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "release-acceptance.yml"


def _job():
    return yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]["bundle-outside-source"]


def _runs():
    return [(s.get("name", ""), s.get("run", "")) for s in _job()["steps"]]


def test_job_runs_in_pull_mode_only():
    job = _job()
    assert job["needs"] == "prepare"
    assert job["if"] == "needs.prepare.outputs.mode == 'pull'"
    assert job["timeout-minutes"] == 40


def test_job_has_no_checkout():
    assert not [s for s in _job()["steps"] if "actions/checkout" in str(s.get("uses", ""))]


def test_job_downloads_the_release_and_checks_sums_before_unpacking():
    run = next(r for n, r in _runs() if n.startswith("Download the release assets"))
    assert 'gh release download "v$OPENTEA_VERSION"' in run
    assert "opencoop-dx-os-$OPENTEA_VERSION-deploy.tar.gz" in run and "opentea-dx-os-$OPENTEA_VERSION.tar.gz" in run
    assert run.index("sha256sum -c") < run.index("tar -xzf")
    assert "SHA256SUMS" in run and "::error::" in run


def test_job_does_not_start_n8n_and_runs_from_the_bundle():
    text = "\n".join(r for _, r in _runs())
    assert "--profile workflow" not in text
    assert "stop n8n" in text  # a 1.46.0 compose starts it outside any profile
    assert "platform/tests/release-acceptance.sh" in text and "cd \"$BUNDLE_DIR\"" in text
    assert "down -v" in _runs()[-1][1]


def test_job_scrubs_logs_before_upload_and_leaves_other_jobs_alone():
    steps = _job()["steps"]
    scrub = next(i for i, s in enumerate(steps) if s.get("id") == "scrub")
    upload = next(i for i, s in enumerate(steps) if str(s.get("uses", "")).startswith("actions/upload-artifact"))
    assert scrub < upload and steps[upload]["if"] == "always() && steps.scrub.outcome == 'success'"
    jobs = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]
    assert list(jobs) == ["prepare", "build", "acceptance", "upgrade-rehearsal", "bundle-outside-source"]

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
    # A 1.46.0 compose starts n8n outside any profile: it is stopped, then the job fails if n8n is still running, before the probe step.
    assert "$COMPOSE stop n8n" in text and "up -d n8n" not in text
    start = dict(_runs())["Start the stack from the bundle folder"]
    assert 'grep -qx n8n <<<"$RUNNING"' in start and "exit 1" in start
    names = [n for n, _ in _runs()]
    assert names.index("Start the stack from the bundle folder") < names.index("Probe the running program")
    assert "platform/tests/release-acceptance.sh" in text and "cd \"$BUNDLE_DIR\"" in text
    assert "down -v" in _runs()[-1][1]


def test_job_scrubs_logs_before_upload_and_leaves_other_jobs_alone():
    steps = _job()["steps"]
    scrub = next(i for i, s in enumerate(steps) if s.get("id") == "scrub")
    upload = next(i for i, s in enumerate(steps) if str(s.get("uses", "")).startswith("actions/upload-artifact"))
    assert scrub < upload and steps[upload]["if"] == "always() && steps.scrub.outcome == 'success'"
    jobs = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]
    assert {"prepare", "build", "acceptance", "upgrade-rehearsal", "bundle-outside-source"} <= set(jobs)
    assert "GH_TOKEN" not in _job()["env"]


def test_job_runs_dxos_validate_from_the_bundle_and_skips_loudly_on_a_release_without_it():
    names = [n for n, _ in _runs()]
    run = dict(_runs())["Run ./dxos from the bundle folder"]
    assert names.index("Start the stack from the bundle folder") < names.index("Run ./dxos from the bundle folder") < names.index("Job summary")
    assert "cd \"$BUNDLE_DIR\"" in run and "./dxos validate miniapps/hello" in run
    # A bundle of an older release has no ./dxos: the step says so on the log and in the summary, it neither passes silently nor fails.
    assert "[ ! -f dxos ]" in run and "::notice::" in run and "needs >= 2.0.2" in run and "proof.md" in run
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "Known gap" not in text and "known gap" not in text

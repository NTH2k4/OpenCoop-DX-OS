# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
"""ADR 0008: the Core starts without n8n (the one non-OSI component), and the release stack runs images only."""
import os
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
COMPOSE = ROOT / "docker" / "docker-compose.yml"
RELEASE = ROOT / "docker" / "docker-compose.release.yml"


class ComposeLoader(yaml.SafeLoader):
    """Compose override files use !reset and !override tags, which plain YAML does not know."""


ComposeLoader.add_multi_constructor("!", lambda loader, suffix, node: None)


def load_compose(path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=ComposeLoader)["services"]


def recipe(makefile, target):
    return makefile.split(f"\n{target}:", 1)[1].split("\n\n", 1)[0]


def test_n8n_is_optional_no_default_command_names_it_and_up_workflow_turns_it_on():
    services = load_compose(COMPOSE)
    assert services["n8n"]["profiles"] == ["workflow"]
    for name, svc in services.items():
        assert "n8n" not in (svc.get("depends_on") or {}), f"{name} depends on the optional n8n"
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    for target in ("platform-up", "up-core", "up-headless", "up", "up-docs", "up-sensors", "up-ai", "up-voice", "up-chat", "up-agent"):
        assert "n8n" not in recipe(makefile, target), f"make {target} names n8n"
    assert "EXTRAS_WORKFLOW := n8n\n" in makefile
    assert "$(COMPOSE) --profile workflow up -d --no-deps $(EXTRAS_WORKFLOW)\n" in recipe(makefile, "up-workflow")


def test_what_needs_n8n_turns_it_on_and_the_core_job_proves_it_runs_without():
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

    def job(name):
        return ci.split(f"\n  {name}:\n", 1)[1].split("\n  # ", 1)[0]

    # The store story installs tea-shop and the acceptance installs hello-node: both carry n8n workflows.
    store = job("browser-store")
    assert store.index("run: make up-workflow") < store.index("tests/e2e/story/app-store.spec.ts")
    # The mini-app smoke starts n8n itself through the documented target, before its first install.
    smoke = (ROOT / "platform" / "tests" / "smoke-apps.sh").read_text(encoding="utf-8")
    assert smoke.index("make up-workflow") < smoke.index("./dxos install miniapps/hello-node")
    # The Core job asserts the absence of n8n after the Quick Start commands, before the agentic smoke installs tea-shop.
    core = job("platform-smoke")
    assert core.index("run: make demo-base-seed") < core.index("run: make web-up") < core.index("smoke-core-without-n8n.sh") < core.index("run: make up-workflow") < core.index("smoke-agentic.sh")
    proof = (ROOT / "platform" / "tests" / "smoke-core-without-n8n.sh").read_text(encoding="utf-8")
    for fact in ("docker ps -a", "docker images", "ANTHROPIC_API_KEY OPENAI_API_KEY GROQ_API_KEY", "user_token", "/manager/dashboard"):
        assert fact in proof, fact


def test_release_stack_runs_prebuilt_images_and_mounts_only_files_the_release_bundle_ships():
    # Every service the base file builds takes an image and drops its build in the release stack, and every bind mount of a runtime
    # service is configuration or data that scripts/package-release.sh puts in the bundle, never application source (apps/, miniapps/).
    base, release = load_compose(COMPOSE), load_compose(RELEASE)
    # dxos-cli is the operator's tool (./dxos, profile tools): it mounts ../miniapps, so it is checked on its own in the next test. The
    # others are test stubs and the mini-app factory. None of them is a service of the running release stack.
    not_runtime = {"dxos-cli", "dxos-telegram-stub", "dxos-zalo-stub", "stt-test-stub", "llm-test-stub", "dxos-builder", "dxos-builder-proxy"}
    script = (ROOT / "scripts" / "package-release.sh").read_text(encoding="utf-8")
    bundle = [line.strip() for line in script.split("BUNDLE_PATHS=(", 1)[1].split(")", 1)[0].splitlines() if line.strip()]
    for name, svc in base.items():
        if name in not_runtime:
            continue
        if svc.get("build"):
            assert release.get(name, {}).get("image") and release[name].get("build") is None, f"{name} is built from source in the release stack"
        for volume in list(svc.get("volumes") or []) + list((release.get(name) or {}).get("volumes") or []):
            volume = re.sub(r"\$\{[^}:]+:-([^}]*)\}", r"\1", volume)  # ${VAR:-default}: the default is what a plain checkout mounts
            host = volume.split(":", 1)[0]
            assert "${" not in host, f"{name} mounts {host}: an interpolated path with no default cannot be checked"
            if not host.startswith((".", "/")):
                continue  # a named volume
            assert not host.startswith("/"), f"{name} mounts the absolute host path {host}"
            path = os.path.normpath(os.path.join("docker", host))
            assert not path.startswith(("apps/", "miniapps/")), f"{name} mounts application source {path}"
            assert any(path == p or path.startswith(p + "/") for p in bundle), f"{name} mounts {path}, which the release bundle does not ship"


def test_dxos_cli_and_every_mount_of_its_service_are_in_the_release_bundle():
    # ./dxos works from an unpacked bundle: the script, the mini-app folders it builds from and each host path the dxos-cli service mounts ship in it.
    script = (ROOT / "scripts" / "package-release.sh").read_text(encoding="utf-8")
    bundle = [line.strip() for line in script.split("BUNDLE_PATHS=(", 1)[1].split(")", 1)[0].splitlines() if line.strip()]
    assert "dxos" in bundle
    for volume in load_compose(COMPOSE)["dxos-cli"]["volumes"]:
        host = re.sub(r"\$\{[^}:]+:-([^}]*)\}", r"\1", volume).split(":", 1)[0]
        path = os.path.normpath(os.path.join("docker", host))
        if path.startswith("docker/runtime/"):
            continue  # runtime state: ./dxos creates it (mkdir -p) before the service starts
        assert any(path == p or path.startswith(p + "/") for p in bundle), f"dxos-cli mounts {path}, which the release bundle does not ship"


def test_down_targets_take_the_workflow_profile_down_too():
    # Compose takes down only the services whose profile is active: without the flag a make down after make up-workflow leaves n8n running.
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    for target in ("platform-down", "down"):
        assert "$(COMPOSE) --profile workflow down" in recipe(makefile, target), target

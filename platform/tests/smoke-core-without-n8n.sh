#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
# Proof that the Core runs without the one non-OSI component (ADR 0008). Run after the documented Quick Start commands
# (make platform-up, seed, make web-up) and before anything installs an app that carries n8n workflows (that install may pull n8n):
# no container and no image of n8n, no external model API key, Keycloak issues a password-grant token to a manager, and the manager dashboard answers 200 for a session built from that token (the web sign-in form is not exercised).
set -euo pipefail
cd "$(dirname "$0")/../.."
source platform/tests/lib.sh
source platform/tests/tokens.sh
source platform/tests/lib-telegram.sh  # web_status_as: a call to the web as a signed-in manager (a session cookie, as a browser)

echo "[core without n8n]"
# The docker command is run on its own first: a pipe into grep would turn a docker failure into a count of 0.
containers="$(docker ps -a --format '{{.Image}}')" || fail "docker ps failed"
images="$(docker images --format '{{.Repository}}')" || fail "docker images failed"
assert_eq "$(grep -ci 'n8n' <<<"$containers" || true)" 0 "no container, running or stopped, uses an n8n image"
assert_eq "$(grep -ci 'n8n' <<<"$images" || true)" 0 "no n8n image is present on this machine"

# A key counts when it is set and is not the placeholder of the example file (your_..._here).
real_value() { [ -n "${1:-}" ] && ! [[ "$1" =~ ^your_.*_here$ ]]; }
for name in ANTHROPIC_API_KEY OPENAI_API_KEY GROQ_API_KEY; do
  ! real_value "${!name:-}" || fail "$name is set in the environment of this job"
  for file in .env.local docker/.env.local; do
    value="$(sed -n "s/^${name}=//p" "$file" | tail -n 1)"
    ! real_value "$value" || fail "$name has a value in $file"
  done
done
pass "no external model API key is set (ANTHROPIC, OPENAI, GROQ: environment, .env.local, docker/.env.local)"
assert_eq "$(sed -n 's/^DXOS_EXTERNAL_LLM=//p' docker/.env.local | tail -n 1)" "" "DXOS_EXTERNAL_LLM is off in docker/.env.local"

kc_wait
ensure_user smoke_manager_tc manager TC
[ -n "$(user_token smoke_manager_tc)" ] && pass "sign-in works: Keycloak issues a token to a manager of TC" || fail "no token for smoke_manager_tc"
assert_eq "$(web_status_as smoke_manager_tc TC /manager/dashboard)" 200 "the manager dashboard answers 200 for a signed-in manager"
echo "core without n8n: passed"

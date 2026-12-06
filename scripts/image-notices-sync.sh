#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
# Copy docker/image-notices (the notice and licence texts every published image carries) into image-notices/ of each of the ten
# image build contexts, because a Dockerfile cannot copy from outside its context. --check changes nothing and exits 1 naming
# each copy that differs, has an extra file or is missing.
# Usage: scripts/image-notices-sync.sh [--check]
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE="$ROOT/docker/image-notices"
# The build contexts of .github/workflows/release.yml, docker-publish.yml and release-acceptance.yml.
CONTEXTS=(
  apps/web
  apps/disease-api
  platform/postgres
  platform/scanner
  apps/web/prisma
  platform/dataops
  platform/agent
  platform/telegram
  platform/zalo
  platform/outbox
)

check=0
case "${1:-}" in
  "") ;;
  --check) check=1 ;;
  *) echo "usage: $0 [--check]" >&2; exit 2 ;;
esac

[ -d "$SOURCE" ] || { echo "missing $SOURCE" >&2; exit 2; }

stale=0
for context in "${CONTEXTS[@]}"; do
  target="$ROOT/$context/image-notices"
  if diff -r "$SOURCE" "$target" >/dev/null 2>&1; then
    continue
  elif [ "$check" = 1 ]; then
    echo "image-notices copy differs or is missing: $context/image-notices (run scripts/image-notices-sync.sh)" >&2
    stale=1
  else
    rm -rf "$target"
    mkdir -p "$target"
    cp -R "$SOURCE/." "$target/"
    echo "synced $context/image-notices"
  fi
done
exit "$stale"

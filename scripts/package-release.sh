#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
#
# Build the two archives of a release from tracked files at HEAD.
# Usage: scripts/package-release.sh <version> <output-dir>
# Produces in <output-dir>:
#   opencoop-dx-os-<version>-source.tar.gz  every tracked file (the source to build from); unpacks into opencoop-dx-os-<version>-source/
#   opencoop-dx-os-<version>-deploy.tar.gz  the deployment bundle (BUNDLE_PATHS); unpacks into opencoop-dx-os-<version>-deploy/
#   SHA256SUMS                              the checksums of both archives
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="${1:?usage: package-release.sh <version> <output-dir>}"
OUT_DIR="${2:?usage: package-release.sh <version> <output-dir>}"
SOURCE_NAME="opencoop-dx-os-${VERSION}-source"
DEPLOY_NAME="opencoop-dx-os-${VERSION}-deploy"

# Everything the release compose stack mounts or needs at deploy time, and what ./dxos needs to validate and install mini-apps
# (dxos, miniapps, the web package.json it reads the core version from); no web application source.
BUNDLE_PATHS=(
  LICENSE
  README.md
  CHANGELOG.md
  THIRD_PARTY_NOTICES.md
  DEPENDENCIES.md
  docs/upgrading.md
  .env.example
  download-model.sh
  download-model.ps1
  models.sha256
  REUSE.toml
  LICENSES
  docker/docker-compose.yml
  docker/docker-compose.release.yml
  docker/docker-compose.public.yml
  docker/docker-compose.demo.yml
  docker/.env.local.example
  docker/postgres-init.sql
  docker/keycloak
  ai-models
  piper-voices
  workflows
  platform
  dxos
  miniapps
  apps/web/package.json
  apps/web/prisma
  scripts/schema-move-rollback-core.sql
  scripts/schema-move-rollback-tea.sql
)

mkdir -p "$OUT_DIR"
OUT_DIR="$(cd "$OUT_DIR" && pwd)"

git -C "$ROOT" archive --format=tar.gz --prefix="${SOURCE_NAME}/" \
  -o "${OUT_DIR}/${SOURCE_NAME}.tar.gz" HEAD

git -C "$ROOT" archive --format=tar.gz --prefix="${DEPLOY_NAME}/" \
  -o "${OUT_DIR}/${DEPLOY_NAME}.tar.gz" HEAD -- "${BUNDLE_PATHS[@]}"

if command -v sha256sum >/dev/null 2>&1; then SUM=(sha256sum); else SUM=(shasum -a 256); fi
(cd "$OUT_DIR" && "${SUM[@]}" "${SOURCE_NAME}.tar.gz" "${DEPLOY_NAME}.tar.gz" > SHA256SUMS)

echo "Created ${OUT_DIR}/${SOURCE_NAME}.tar.gz"
echo "Created ${OUT_DIR}/${DEPLOY_NAME}.tar.gz"

#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
#
# Write SPDX JSON software bills of materials with a pinned Syft (https://github.com/anchore/syft, Apache-2.0).
# Usage: scripts/sbom.sh <output-dir> [image ...]
#   <output-dir>/source.spdx.json        the tracked files at HEAD (git archive, so untracked files such as .env never enter)
#   <output-dir>/<image-name>.spdx.json  one per image named on the command line (the image must be pullable or local)
# Syft is downloaded into $SYFT_CACHE (default ~/.cache/dxos-syft) and checked against the SHA-256 below, which comes
# from the project's published syft_1.57.2_checksums.txt, on every run. Only that verified binary is used.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="${1:?usage: sbom.sh <output-dir> [image ...]}"
shift

SYFT_VERSION="1.57.2"
case "$(uname -s)-$(uname -m)" in
  Linux-x86_64)                SYFT_OS_ARCH="linux_amd64";  SYFT_SHA256="ad92bd3ec1b94a3df01d4d0aec199afa9c42b72e86da436ff5f837914d32706b" ;;
  Linux-aarch64|Linux-arm64)   SYFT_OS_ARCH="linux_arm64";  SYFT_SHA256="8efe605309c98798e1ee0cffdcf8c05ca26819b4cd44c0b03650f1e963e9bdb6" ;;
  Darwin-arm64)                SYFT_OS_ARCH="darwin_arm64"; SYFT_SHA256="38afbcc03a9d9afac2d7572432fd2c435e051e03930582ea90f4710ffb515224" ;;
  Darwin-x86_64)               SYFT_OS_ARCH="darwin_amd64"; SYFT_SHA256="73c6100bc43fbcc1c99aed3428d859c6289c4076be7e296dde7e427324c15908" ;;
  *) echo "sbom.sh: no pinned Syft for $(uname -s)-$(uname -m)" >&2; exit 2 ;;
esac

sha256_of() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi; }

# Always the archive downloaded from the release and checked against the pinned hash (a `syft` on PATH is not trusted).
# The cached archive is re-hashed on every run, then unpacked fresh.
CACHE="${SYFT_CACHE:-$HOME/.cache/dxos-syft}/$SYFT_VERSION"
tarball="$CACHE/syft.tar.gz"
mkdir -p "$CACHE"
if [[ ! -f "$tarball" ]] || [[ "$(sha256_of "$tarball")" != "$SYFT_SHA256" ]]; then
  rm -f "$tarball"
  curl -fsSL -o "$tarball" "https://github.com/anchore/syft/releases/download/v${SYFT_VERSION}/syft_${SYFT_VERSION}_${SYFT_OS_ARCH}.tar.gz"
  if [[ "$(sha256_of "$tarball")" != "$SYFT_SHA256" ]]; then
    echo "sbom.sh: Syft ${SYFT_VERSION} archive does not match the pinned SHA-256" >&2
    rm -f "$tarball"
    exit 1
  fi
fi
rm -f "$CACHE/syft"
tar -xzf "$tarball" -C "$CACHE" syft
SYFT="$CACHE/syft"

mkdir -p "$OUT_DIR"
OUT_DIR="$(cd "$OUT_DIR" && pwd)"

SRC="$(mktemp -d)"
trap 'rm -rf "$SRC"' EXIT
git -C "$ROOT" archive HEAD | tar -x -C "$SRC"
"$SYFT" scan "dir:$SRC" --source-name opencoop-dx-os --source-version "$(git -C "$ROOT" describe --tags --always)" \
  -o "spdx-json=$OUT_DIR/source.spdx.json" -q
echo "Wrote $OUT_DIR/source.spdx.json"

for image in "$@"; do
  file="$(printf '%s' "$image" | tr '/:@' '___')"
  "$SYFT" scan "$image" -o "spdx-json=$OUT_DIR/${file}.spdx.json" -q
  echo "Wrote $OUT_DIR/${file}.spdx.json"
done

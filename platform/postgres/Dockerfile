# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
FROM postgres:16.14-bookworm
RUN apt-get update \
 && apt-get install -y --no-install-recommends postgresql-16-postgis-3 postgresql-16-pgvector \
 && rm -rf /var/lib/apt/lists/*
# Third-party notice and licence texts (docker/image-notices, copied here by scripts/image-notices-sync.sh).
COPY image-notices /usr/share/doc/opencoop-dx-os/

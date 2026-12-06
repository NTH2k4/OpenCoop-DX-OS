# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
# Python stdlib only: the relay and the stub ZNS API need no third-party packages.
FROM python:3.12.15-slim-bookworm
RUN useradd --system --no-create-home --uid 10001 zalo
WORKDIR /app
COPY dxos_zalo ./dxos_zalo
# Third-party notice and licence texts (docker/image-notices, copied here by scripts/image-notices-sync.sh).
COPY image-notices /usr/share/doc/opencoop-dx-os/
USER zalo
CMD ["python", "-m", "dxos_zalo"]

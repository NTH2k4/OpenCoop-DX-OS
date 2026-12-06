# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 OpenTea Developers
# Milestone M0 skeleton uses Python stdlib only; later milestones add requirements.txt.
FROM python:3.12.15-slim-bookworm
RUN useradd --system --no-create-home --uid 10001 agent
WORKDIR /app
COPY dxos_agent ./dxos_agent
# Third-party notice and licence texts (docker/image-notices, copied here by scripts/image-notices-sync.sh).
COPY image-notices /usr/share/doc/opencoop-dx-os/
USER agent
CMD ["python", "-m", "dxos_agent"]

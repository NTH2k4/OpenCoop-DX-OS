// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

export function isHarvestSafe(safeHarvestDate: Date | null): boolean {
  if (!safeHarvestDate) return false;
  return safeHarvestDate.getTime() <= Date.now();
}

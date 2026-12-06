// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { CropCyclePort } from '../../domain/farm/ports/CropCyclePort'

export class UpdateHarvestDateUseCase {
  constructor(private readonly cropCyclePort: CropCyclePort) {}

  async execute(cycleId: string, newDate: string): Promise<void> {
    return this.cropCyclePort.updateEstimatedHarvestDate(cycleId, newDate)
  }
}

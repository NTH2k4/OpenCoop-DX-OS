// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { CropCyclePort } from '../../domain/farm/ports/CropCyclePort'
import { HarvestEvent } from '../../domain/farm/entities/HarvestEvent'

export class GetUnscheduledCyclesUseCase {
  constructor(private readonly cropCyclePort: CropCyclePort) {}

  async execute(htxProfileId: string): Promise<HarvestEvent[]> {
    return this.cropCyclePort.getUnscheduledActiveCycles(htxProfileId)
  }
}

// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { HarvestEvent } from '../entities/HarvestEvent'

export interface CropCyclePort {
  /** With `farmerUserId`, only the cycles of that farmer's household. */
  getHarvestSchedule(htxProfileId: string, startDate: string, endDate: string, farmerUserId?: string): Promise<HarvestEvent[]>
  updateEstimatedHarvestDate(cycleId: string, newDate: string): Promise<void>
  getUnscheduledActiveCycles(htxProfileId: string): Promise<HarvestEvent[]>
  /** Moves a HARVESTED parcel to TENDING and opens its next round, atomically; null when the parcel is not HARVESTED. */
  startNextRound(parcelId: string): Promise<{ cycleId: string; season: string } | null>
}

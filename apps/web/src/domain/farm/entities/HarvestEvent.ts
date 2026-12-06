// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

export interface HarvestEvent {
  cycleId: string
  parcelId: string
  parcelName: string | null
  householdName: string
  cropType: string
  estimatedYieldKg: number | null
  estimatedHarvestDate: string | null
  safeHarvestDate: string | null
  status: 'SAFE' | 'WARNING' | 'DANGER'
  /** The activity whose withdrawal period ends last: what was applied, when, and for how long. */
  treatment?: { activity: string; product: string | null; date: string; withdrawalDays: number | null } | null
  harvestedAt?: string | null
  parcelStatus?: string
  /** True when the officer may approve the harvest of this flush now. */
  canApprove?: boolean
}

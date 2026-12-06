// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { type HtxProfile } from '@/domain/profile/entities/HtxProfile'
import { type HtxProfileUpdateInput } from '@/lib/validations/htx-profile.schema'

export interface HtxProfileRepository {
  getProfile(htxCode: string): Promise<HtxProfile | null>
  updateProfile(htxCode: string, data: HtxProfileUpdateInput): Promise<HtxProfile>
}

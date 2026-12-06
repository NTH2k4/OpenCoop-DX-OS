// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import type { HtxProfileRepository } from '@/domain/profile/ports/HtxProfileRepository'
import type { HtxProfile } from '@/domain/profile/entities/HtxProfile'
import type { HtxProfileUpdateInput } from '@/lib/validations/htx-profile.schema'

export class UpdateHtxProfileUseCase {
  constructor(private readonly htxProfileRepo: HtxProfileRepository) {}

  async execute(htxCode: string, data: HtxProfileUpdateInput): Promise<HtxProfile> {
    const updatedProfile = await this.htxProfileRepo.updateProfile(htxCode, data)
    return updatedProfile
  }
}

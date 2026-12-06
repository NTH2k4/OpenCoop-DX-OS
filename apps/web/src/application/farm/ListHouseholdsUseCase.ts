// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { HouseholdPort } from '@/domain/farm/ports/HouseholdPort'

export class ListHouseholdsUseCase {
  constructor(private readonly householdPort: Pick<HouseholdPort, 'findAll'>) {}

  async execute(htxProfileId: string) {
    return this.householdPort.findAll(htxProfileId)
  }
}

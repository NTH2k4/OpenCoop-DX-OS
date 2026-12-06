// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { HouseholdPort } from '@/domain/farm/ports/HouseholdPort'

export class GetFarmerHouseholdUseCase {
  constructor(private readonly householdPort: HouseholdPort) {}

  async execute(userId: string) {
    return this.householdPort.findByKeycloakUserId(userId)
  }
}

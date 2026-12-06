// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { HouseholdPort, CreateHouseholdData } from '@/domain/farm/ports/HouseholdPort'

export class CreateHouseholdUseCase {
  constructor(private readonly householdPort: HouseholdPort) {}

  async execute(data: CreateHouseholdData) {
    return this.householdPort.create(data)
  }
}

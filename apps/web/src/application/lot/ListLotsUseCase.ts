// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { LotPort, LotFilters } from '@/domain/lot/ports/LotPort'

export class ListLotsUseCase {
  constructor(private readonly lotPort: Pick<LotPort, 'findAll'>) {}

  async execute(filters: LotFilters) {
    return this.lotPort.findAll(filters)
  }
}

// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { LotPort } from '@/domain/lot/ports/LotPort'

export class GetLotUseCase {
  constructor(private readonly lotPort: Pick<LotPort, 'findById'>) {}

  async execute(id: string) {
    return this.lotPort.findById(id)
  }
}

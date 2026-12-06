// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { IBulletinRepository, Bulletin } from '@/domain/repositories/IBulletinRepository'
import { NotFoundError } from '@/domain/errors/NotFoundError'

export class GetLatestBulletinUseCase {
  constructor(private readonly bulletinRepo: Pick<IBulletinRepository, 'getLatestBulletin'>) {}

  async execute(commodity: string, htxCode: string): Promise<Bulletin> {
    const bulletin = await this.bulletinRepo.getLatestBulletin(commodity, htxCode)

    if (!bulletin) {
      throw new NotFoundError(`Không tìm thấy bản tin cho nông sản: ${commodity}`)
    }

    return bulletin
  }
}

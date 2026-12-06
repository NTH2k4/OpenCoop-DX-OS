// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { IBulletinRepository, Bulletin } from '../../domain/repositories/IBulletinRepository';

export class GetLatestBulletinUseCase {
  constructor(private readonly repository: IBulletinRepository) {}

  async execute(commodity: string, htxCode: string): Promise<Bulletin | null> {
    return this.repository.getLatestBulletin(commodity, htxCode);
  }
}

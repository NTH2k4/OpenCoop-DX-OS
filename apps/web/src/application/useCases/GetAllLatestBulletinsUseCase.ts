// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { IBulletinRepository, Bulletin } from '../../domain/repositories/IBulletinRepository';

export class GetAllLatestBulletinsUseCase {
  constructor(private repository: Pick<IBulletinRepository, 'getAllLatestBulletins'>) {}

  async execute(htxCode: string): Promise<Bulletin[]> {
    return this.repository.getAllLatestBulletins(htxCode);
  }
}

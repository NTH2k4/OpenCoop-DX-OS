// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { IBulletinRepository } from '../../domain/repositories/IBulletinRepository';

export class GetAvailableCommoditiesUseCase {
  constructor(private repository: IBulletinRepository) {}

  async execute(htxCode: string): Promise<string[]> {
    return this.repository.getAvailableCommodities(htxCode);
  }
}

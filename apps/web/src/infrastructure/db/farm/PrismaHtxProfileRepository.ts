// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { prisma } from '@/infrastructure/db/prisma.client'
import { HtxProfilePort, HtxProfile } from '@/domain/farm/ports/HtxProfilePort'

export class PrismaHtxProfileRepository implements HtxProfilePort {
  async findByCode(htxCode: string): Promise<HtxProfile | null> {
    const htx = await prisma.htxProfile.findUnique({ where: { htx_code: htxCode } })
    if (!htx) return null
    return {
      id: htx.id,
      name: htx.name,
      enabledPacks: htx.enabled_packs,
    }
  }
}

// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { JournalPort, JournalFilters } from '@/domain/journal/ports/JournalPort'

export class ListJournalEntriesUseCase {
  constructor(private readonly journalPort: Pick<JournalPort, 'findAll'>) {}

  async execute(filters: JournalFilters) {
    return this.journalPort.findAll(filters)
  }
}

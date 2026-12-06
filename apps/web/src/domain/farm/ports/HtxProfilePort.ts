// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

export interface HtxProfile {
  id: string
  name: string
  enabledPacks?: string[]
  // Add other fields as needed
}

export interface HtxProfilePort {
  findByCode(htxCode: string): Promise<HtxProfile | null>
}

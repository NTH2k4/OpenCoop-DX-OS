// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { ParcelPort, CreateParcelData } from '@/domain/farm/ports/ParcelPort'

export class CreateParcelUseCase {
  constructor(private readonly parcelPort: ParcelPort) {}

  async execute(data: CreateParcelData) {
    return this.parcelPort.create(data)
  }
}

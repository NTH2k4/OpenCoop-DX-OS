// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

export class ForbiddenError extends Error {
  constructor(message: string, readonly code: string = 'FORBIDDEN') {
    super(message)
    this.name = 'ForbiddenError'
  }
}

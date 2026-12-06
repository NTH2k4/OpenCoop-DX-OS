// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { DomainError } from './DomainError'

export class ValidationError extends DomainError {
  /** `code` is what the API answers; the default is the generic VALIDATION_ERROR. */
  constructor(message: string, readonly code: string = 'VALIDATION_ERROR') {
    super(message)
    this.name = 'ValidationError'
  }
}

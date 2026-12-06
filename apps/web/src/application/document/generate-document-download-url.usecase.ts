// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { DocumentStoragePort } from '@/domain/document/ports/document-storage.port'

export interface GenerateDocumentDownloadUrlCommand {
  key: string
  download: boolean
}

export class GenerateDocumentDownloadUrlUseCase {
  constructor(private readonly storagePort: DocumentStoragePort) {}

  async execute(command: GenerateDocumentDownloadUrlCommand) {
    if (!command.key) {
      throw new Error('key is required')
    }

    // Ensure key starts with para/ to prevent exposing private objects
    if (!command.key.startsWith('para/')) {
      throw new Error('Invalid key. Access denied to non-PARA documents.')
    }

    // Expire in 15 mins (900s); the public certificate path signs through MinioStorageAdapter with its own 3600 s
    const url = await this.storagePort.generateDownloadUrl(command.key, command.download, 900)
    
    return { url }
  }
}

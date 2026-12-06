// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

export interface TtsPort {
  synthesize(text: string): Promise<ReadableStream>
  checkHealth(): Promise<boolean>
}

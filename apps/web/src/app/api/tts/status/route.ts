// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { NextResponse } from 'next/server'
import { PiperTtsAdapter } from '@/infrastructure/tts/PiperTtsAdapter'

export async function GET() {
  const adapter = new PiperTtsAdapter()
  const isAvailable = await adapter.checkHealth()
  
  return NextResponse.json({ available: isAvailable })
}

// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { NextResponse } from 'next/server'
import { auth } from '@/auth'

export async function GET() {
  // Development aid only: a production build does not expose the session here.
  if (process.env.NODE_ENV === 'production') return new NextResponse(null, { status: 404 })
  const session = await auth()
  return NextResponse.json({ session })
}

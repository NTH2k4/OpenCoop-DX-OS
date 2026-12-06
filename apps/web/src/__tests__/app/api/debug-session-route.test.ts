/** @jest-environment node */
// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { GET } from '@/app/api/debug/session/route'
import { auth } from '@/auth'

jest.mock('@/auth', () => ({ auth: jest.fn() }))

describe('GET /api/debug/session', () => {
  const env = process.env as Record<string, string | undefined>
  const saved = env.NODE_ENV
  afterEach(() => {
    env.NODE_ENV = saved
  })

  it('returns the session outside production', async () => {
    ;(auth as jest.Mock).mockResolvedValue({ user: { id: 'u1' } })
    env.NODE_ENV = 'development'
    const res = await GET()
    expect(res.status).toBe(200)
    expect(await res.json()).toEqual({ session: { user: { id: 'u1' } } })
  })

  it('answers 404 in production without reading the session', async () => {
    ;(auth as jest.Mock).mockClear()
    env.NODE_ENV = 'production'
    const res = await GET()
    expect(res.status).toBe(404)
    expect(auth).not.toHaveBeenCalled()
  })
})

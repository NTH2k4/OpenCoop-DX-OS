// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

describe('KEYCLOAK_REALM', () => {
  const saved = { ...process.env }
  afterEach(() => {
    process.env = { ...saved }
    jest.resetModules()
  })

  function load(realm?: string) {
    jest.resetModules()
    delete process.env.KEYCLOAK_REALM
    delete process.env.KEYCLOAK_INTERNAL_URL
    delete process.env.KEYCLOAK_ISSUER
    if (realm !== undefined) process.env.KEYCLOAK_REALM = realm
    return require('@/lib/auth/token-refresh') as typeof import('@/lib/auth/token-refresh')
  }

  it('defaults to agrimarket', () => {
    const mod = load()
    expect(mod.KEYCLOAK_REALM).toBe('agrimarket')
    expect(mod.KEYCLOAK_INTERNAL).toBe('http://localhost:8080/realms/agrimarket')
  })

  it('treats an empty value as unset', () => {
    expect(load('').KEYCLOAK_REALM).toBe('agrimarket')
  })

  it('reads the realm from the environment', () => {
    const mod = load('coop')
    expect(mod.KEYCLOAK_REALM).toBe('coop')
    expect(mod.KEYCLOAK_INTERNAL).toBe('http://localhost:8080/realms/coop')
  })
})

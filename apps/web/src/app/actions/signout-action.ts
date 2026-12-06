// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

'use server'

import { signOut } from '@/auth'

/**
 * Server action to handle user sign out.
 * This ensures the sign-out process is executed server-side, 
 * terminating the NextAuth session and ending the Keycloak session (back-channel logout with the refresh token) via events.signOut.
 */
export async function signOutAction() {
  await signOut({ redirectTo: '/login' })
}

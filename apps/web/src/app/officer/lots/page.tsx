// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { isLabsEnabled } from '@/lib/labs'
import { auth } from '@/auth'
import { redirect } from 'next/navigation'
import { LotList } from './_components/LotList'

export default async function OfficerLotsPage() {
  const session = await auth()
  if (!session || session.user?.role !== 'officer') {
    redirect('/login')
  }

  return <LotList labsEnabled={isLabsEnabled()} />
}

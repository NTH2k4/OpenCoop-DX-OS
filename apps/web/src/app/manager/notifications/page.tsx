// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { auth } from '@/auth'
import { redirect } from 'next/navigation'
import { ManagerNotifications } from './ManagerNotifications'

export const metadata = {
  title: 'Thông báo',
  description: 'Quản lý thông báo',
}

export default async function ManagerNotificationsPage() {
  const session = await auth()
  if (!session) redirect('/login')
  if (session.user.role !== 'manager') redirect('/unauthorized')

  return <ManagerNotifications />
}

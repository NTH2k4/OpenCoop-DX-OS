// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { auth } from '@/auth'
import { redirect } from 'next/navigation'
import { NotificationInbox } from '@/components/features/notification/NotificationInbox'

export const metadata = {
  title: 'Thông báo',
  description: 'Quản lý thông báo',
}

export default async function OfficerNotificationsPage() {
  const session = await auth()
  if (!session) redirect('/login')
  if (session.user.role !== 'officer') redirect('/unauthorized')

  return <NotificationInbox role="officer" />
}

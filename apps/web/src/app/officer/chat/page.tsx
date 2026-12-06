// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { redirect } from 'next/navigation'
import { auth } from '@/auth'
import { ChatInterface } from '@/components/ui/chat-interface/chat-interface'

export const metadata = {
  title: 'Chatbot',
  description: 'Hỏi đáp thông tin kỹ thuật canh tác với trợ lý AI',
}

export default async function OfficerChatPage() {
  const session = await auth()
  if (!session) redirect('/login')

  const role = (session.user as { role?: string }).role
  if (role !== 'officer') redirect('/unauthorized')

  return (
    <ChatInterface role="officer" workspace={{ htxCode: session.user.htxCode }} />
  )
}

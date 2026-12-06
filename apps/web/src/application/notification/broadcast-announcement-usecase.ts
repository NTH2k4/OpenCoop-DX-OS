// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { NotificationPort, NotificationOwner } from '@/domain/ports/notification-port';

export class BroadcastAnnouncementUseCase {
  constructor(private readonly notificationRepo: NotificationPort) {}

  async execute(title: string, body: string, senderId: string, recipientIds: string[], owner: NotificationOwner): Promise<void> {
    if (!title || title.trim() === '') {
      throw new Error('Title is required');
    }
    if (!body || body.trim() === '') {
      throw new Error('Body is required');
    }

    await this.notificationRepo.broadcastAnnouncement(title, body, senderId, recipientIds, owner);
  }
}

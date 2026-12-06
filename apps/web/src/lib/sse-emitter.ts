// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { EventEmitter } from 'events';

class SSEEmitter extends EventEmitter {}

// Use a global singleton to ensure the event emitter is shared across module reloads in Next.js development
const globalForSSEEmitter = global as unknown as { sseEmitter: SSEEmitter };

export const sseEmitter = globalForSSEEmitter.sseEmitter || new SSEEmitter();

if (process.env.NODE_ENV !== 'production') {
  globalForSSEEmitter.sseEmitter = sseEmitter;
}

export const SSE_EVENTS = {
  NEW_NOTIFICATION: 'new_notification',
};

// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { z } from 'zod';

export const weatherSchema = z.object({
  date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, { message: 'Invalid date format (must be YYYY-MM-DD)' }),
  parcelId: z.string().cuid({ message: 'Invalid parcel ID' }),
});

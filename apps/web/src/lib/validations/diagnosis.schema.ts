// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { z } from 'zod'

export const diagnosisSchema = z.object({
  parcel_id: z.string().cuid({ message: 'Invalid parcel ID format' }),
})

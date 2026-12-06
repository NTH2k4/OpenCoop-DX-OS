// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { redirect } from 'next/navigation'

/** The farmer's tickets now live in the "Sổ tiền" page as a tab; the old address keeps working. */
export default function FarmerLeafTicketsRedirect() {
  redirect('/farmer/ledger')
}

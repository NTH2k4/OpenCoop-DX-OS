// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { SettlementSlip } from '@/components/features/ledger/SettlementSlip'

/** The farmer's own slip: the API returns it masked for this role, so the page needs no extra check. */
export default function FarmerSlipPage({ params }: { params: { id: string; lineId: string } }) {
  return <SettlementSlip periodId={params.id} lineId={params.lineId} backHref="/farmer/ledger" />
}

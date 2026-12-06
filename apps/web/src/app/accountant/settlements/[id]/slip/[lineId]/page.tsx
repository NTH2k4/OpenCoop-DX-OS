// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { SettlementSlip } from '@/components/features/ledger/SettlementSlip'

export default function AccountantSlipPage({ params }: { params: { id: string; lineId: string } }) {
  return <SettlementSlip periodId={params.id} lineId={params.lineId} backHref={`/accountant/settlements/${params.id}`} />
}

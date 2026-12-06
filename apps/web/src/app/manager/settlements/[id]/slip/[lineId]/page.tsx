// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { SettlementSlip } from '@/components/features/ledger/SettlementSlip'

export default function ManagerSlipPage({ params }: { params: { id: string; lineId: string } }) {
  return <SettlementSlip periodId={params.id} lineId={params.lineId} backHref={`/manager/settlements/${params.id}`} />
}

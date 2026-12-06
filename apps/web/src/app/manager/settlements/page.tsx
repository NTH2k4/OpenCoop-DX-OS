// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { SettlementList } from '@/components/features/ledger/SettlementList'
import styles from '@/components/features/ledger/ledger.module.css'
import landscape from '@/components/features/weighing/weighing.module.css'

export default function ManagerSettlementsPage() {
  return (
    <div className={`${landscape.weighingPage} ${styles.settlementPage}`}>
      <header className={`${landscape.weighingHero} ${styles.settlementHero}`}>
        <div>
          <h1>Quyết toán</h1>
          <p>Tổng hợp, đối soát và thanh toán cho thành viên, hộ tham gia sản xuất.</p>
        </div>
      </header>
      <SettlementList basePath="/manager" />
    </div>
  )
}

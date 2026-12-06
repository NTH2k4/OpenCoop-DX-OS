// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import landscape from '@/components/features/weighing/weighing.module.css'
import styles from '@/components/features/certificates/certificates.module.css'
import { CertificatesPanel } from '@/components/features/certificates/CertificatesPanel'

export default function ManagerCertificatesPage() {
  return (
    <div className={landscape.weighingPage}>
      <header className={`${landscape.weighingHero} ${styles.certificateHero}`}>
        <div>
          <h1>Chứng nhận</h1>
          <p>Chứng nhận VietGAP, OCOP, hữu cơ của HTX. Chỉ gắn chứng nhận còn hiệu lực vào lô xuất QR.</p>
        </div>
      </header>
      <CertificatesPanel canRevoke managerView />
    </div>
  )
}

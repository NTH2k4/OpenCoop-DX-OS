// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { Boxes } from 'lucide-react'
import { PageHeader } from '@/components/ui/PageHeader'
import kit from '@/components/features/farmer-web/kit.module.css'
import { InputsPanel } from '@/components/features/ledger/InputsPanel'

export default function AccountantInputsPage() {
  return (
    <div className={kit.page}>
      <PageHeader icon={<Boxes size={28} />} title="Vật tư" description="Danh mục vật tư, cấp ứng cho hộ và tài khoản nhận tiền." />
      <InputsPanel />
    </div>
  )
}

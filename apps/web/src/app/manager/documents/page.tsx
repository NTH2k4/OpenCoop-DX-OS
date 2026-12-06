// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import { Metadata } from 'next'
import { DocumentsScreen } from '@/components/features/document-lifecycle/DocumentsScreen'
import { requireTenant } from '@/lib/api/tenant'
import { isDocumentClassificationEnabled } from '@/lib/document-classification'

export const metadata: Metadata = {
  title: 'Kho tài liệu P.A.R.A',
}

export default async function DocumentsPage() {
  const { htxCode, role } = await requireTenant()
  return (
    <div className="h-full">
      <DocumentsScreen htxCode={htxCode} role={role === 'manager' ? 'manager' : 'officer'} canLabel={role === 'manager' && isDocumentClassificationEnabled()} />
    </div>
  )
}

// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers

import dynamic from 'next/dynamic'

const FarmZoneWorkspace = dynamic(() => import('./_components/FarmZoneWorkspace'), {
  ssr: false,
  loading: () => <p role="status">Đang tải vùng trồng…</p>,
})

export default function Page() {
  return <FarmZoneWorkspace />
}

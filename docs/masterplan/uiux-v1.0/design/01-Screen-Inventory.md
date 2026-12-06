<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->
# Screen Inventory — baseline Workspace v4 và DX-OS

**Căn cứ:** Git tree được truy xuất từ 2 commit cố định, `OpenCoop-UI-Workspace@f74cd38935c9b6a3ffadd14cb92a5e62b27e4c4a` và `OpenCoop-DX-OS@0209a50a6d3339ab69e535b57a8da33923558bcf`. Cả hai tree không bị truncate; mỗi repo có 118 file `page.tsx` trong `apps/web/src/app`. 116 đường dẫn chung, 2 riêng mỗi repo, hợp 120 đường dẫn. Đây là kiểm kê route ở mức cây Git, **không phải kiểm toán runtime của từng page hay mọi nội dung iframe/mini-app**. Không tự kết luận page hoạt động hoặc role có quyền chỉ từ sự tồn tại đường dẫn.

- [Workspace v4 tree](../../../../apps/web/src/app)
- [Core tree](https://github.com/maiychrus25/OpenCoop-DX-OS/tree/0209a50a6d3339ab69e535b57a8da33923558bcf/apps/web/src/app)
- [Workspace Shell](../../../../apps/web/src/components/layout/WorkspaceShell)
- [Theme tokens](../../../../apps/web/src/styles/globals.css)

## Quyết định kiểm kê
KEEP = giữ UI/nghiệp vụ hiện hữu, kiểm tra tương thích; IMPROVE = đề xuất chỉnh trải nghiệm trong phạm vi WP; INTEGRATE = hợp nhất vào shell/action hub, không nhân đôi nghiệp vụ; VERIFY = cần kiểm tra route/permission/runtime trước sửa; không route nào được đề xuất xóa tự động. Các route dynamic dùng pattern đúng theo source (không coi là một số lượng screen instance hữu hạn). `(auth)` là route group, không phải URL segment.

## Ma trận route (120 đường dẫn union)

| Route pattern (source) | Baseline | Quyết định | UX | Design view | WP |
|---|---|---|---|---|---|
| [`/`](../../../../apps/web/src/app/page.tsx) | Both | KEEP / VERIFY | UX01 | shell / auth state | WP-01,22 |
| [`(auth)/login`](../../../../apps/web/src/app/(auth)/login/page.tsx) | Both | KEEP / VERIFY | UX01 | shell / auth state | WP-01,22 |
| [`(auth)/register`](../../../../apps/web/src/app/(auth)/register/page.tsx) | Both | KEEP / VERIFY | UX01 | shell / auth state | WP-01,22 |
| [`accountant/ai`](../../../../apps/web/src/app/accountant/ai/page.tsx) | Both | IMPROVE | UX11 | ai / agent / trace | WP-19,20,21 |
| [`accountant/apps/[id]/[[...path]]`](../../../../apps/web/src/app/accountant/apps/%5Bid%5D/%5B%5B...path%5D%5D/page.tsx) | Both | KEEP / INTEGRATE | UX01,03 | store / launcher | WP-01,14 |
| [`accountant/chat`](../../../../apps/web/src/app/accountant/chat/page.tsx) | Both | INTEGRATE | UX11 | assistant | WP-19,20 |
| [`accountant/dashboard`](../../../../apps/web/src/app/accountant/dashboard/page.tsx) | Both | IMPROVE | UX02 | accountant | WP-08 |
| [`accountant/inputs`](../../../../apps/web/src/app/accountant/inputs/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`accountant/leaf-tickets`](../../../../apps/web/src/app/accountant/leaf-tickets/page.tsx) | Both | KEEP / IMPROVE | UX02 | weigh / tea | WP-13 |
| [`accountant/notifications`](../../../../apps/web/src/app/accountant/notifications/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`accountant/profile`](../../../../apps/web/src/app/accountant/profile/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`accountant/reports`](../../../../apps/web/src/app/accountant/reports/page.tsx) | Both | IMPROVE | UX10 | reports / metrics | WP-16,17,24 |
| [`accountant/reports/view`](../../../../apps/web/src/app/accountant/reports/view/page.tsx) | Both | IMPROVE | UX10 | reports / metrics | WP-16,17,24 |
| [`accountant/sales`](../../../../apps/web/src/app/accountant/sales/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`accountant/sales/[id]`](../../../../apps/web/src/app/accountant/sales/%5Bid%5D/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`accountant/sales/new`](../../../../apps/web/src/app/accountant/sales/new/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`accountant/settlements`](../../../../apps/web/src/app/accountant/settlements/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`accountant/settlements/[id]`](../../../../apps/web/src/app/accountant/settlements/%5Bid%5D/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`accountant/settlements/[id]/slip/[lineId]`](../../../../apps/web/src/app/accountant/settlements/%5Bid%5D/slip/%5BlineId%5D/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`accountant/weighing`](../../../../apps/web/src/app/accountant/weighing/page.tsx) | Both | KEEP / IMPROVE | UX02 | weigh / tea | WP-13 |
| [`accountant/weighing/[id]/print`](../../../../apps/web/src/app/accountant/weighing/%5Bid%5D/print/page.tsx) | Both | KEEP / IMPROVE | UX02 | weigh / tea | WP-13 |
| [`farmer/apps/[id]/[[...path]]`](../../../../apps/web/src/app/farmer/apps/%5Bid%5D/%5B%5B...path%5D%5D/page.tsx) | Both | KEEP / INTEGRATE | UX01,03 | store / launcher | WP-01,14 |
| [`farmer/bulletin`](../../../../apps/web/src/app/farmer/bulletin/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`farmer/bulletin-notifications`](../../../../apps/web/src/app/farmer/bulletin-notifications/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`farmer/dashboard`](../../../../apps/web/src/app/farmer/dashboard/page.tsx) | Both | IMPROVE | UX02 | farmer | WP-08 |
| [`farmer/diagnosis`](../../../../apps/web/src/app/farmer/diagnosis/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`farmer/handbook`](../../../../apps/web/src/app/farmer/handbook/page.tsx) | Both | IMPROVE | UX07,13 | knowledge / doc / sandbox | WP-07,11 |
| [`farmer/journal`](../../../../apps/web/src/app/farmer/journal/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`farmer/journal/[id]/edit`](../../../../apps/web/src/app/farmer/journal/%5Bid%5D/edit/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`farmer/journal/new`](../../../../apps/web/src/app/farmer/journal/new/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`farmer/leaf-tickets`](../../../../apps/web/src/app/farmer/leaf-tickets/page.tsx) | Both | KEEP / IMPROVE | UX02 | weigh / tea | WP-13 |
| [`farmer/ledger`](../../../../apps/web/src/app/farmer/ledger/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`farmer/notifications`](../../../../apps/web/src/app/farmer/notifications/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`farmer/profile`](../../../../apps/web/src/app/farmer/profile/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`farmer/schedule`](../../../../apps/web/src/app/farmer/schedule/page.tsx) | Both | KEEP / INTEGRATE | UX02,06 | calendar / role home | WP-06,08,13 |
| [`farmer/settlements/[id]/slip/[lineId]`](../../../../apps/web/src/app/farmer/settlements/%5Bid%5D/slip/%5BlineId%5D/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`htx/[htx_code]`](../../../../apps/web/src/app/htx/%5Bhtx_code%5D/page.tsx) | Both | KEEP | — | Ngoài redesign v1.0 | WP-13,22 |
| [`manager/ai`](../../../../apps/web/src/app/manager/ai/page.tsx) | Both | IMPROVE | UX11 | ai / agent / trace | WP-19,20,21 |
| [`manager/ai/apps`](../../../../apps/web/src/app/manager/ai/apps/page.tsx) | Both | KEEP / VERIFY | UX11 | ai / agent / trace | WP-19,20,21 |
| [`manager/ai/apps/[id]`](../../../../apps/web/src/app/manager/ai/apps/%5Bid%5D/page.tsx) | Both | KEEP / VERIFY | UX11 | ai / agent / trace | WP-19,20,21 |
| [`manager/ai/events`](../../../../apps/web/src/app/manager/ai/events/page.tsx) | UI only | INTEGRATE | UX09 | workflow / run | WP-12 |
| [`manager/ai/settings`](../../../../apps/web/src/app/manager/ai/settings/page.tsx) | Both | KEEP / VERIFY | UX11 | ai / agent / trace | WP-19,20,21 |
| [`manager/ai/workflows`](../../../../apps/web/src/app/manager/ai/workflows/page.tsx) | UI only | INTEGRATE | UX09 | workflow / run | WP-12 |
| [`manager/app-store`](../../../../apps/web/src/app/manager/app-store/page.tsx) | Both | KEEP / INTEGRATE | UX01,03 | store / launcher | WP-01,14 |
| [`manager/app-store/[id]`](../../../../apps/web/src/app/manager/app-store/%5Bid%5D/page.tsx) | Both | KEEP / INTEGRATE | UX01,03 | store / launcher | WP-01,14 |
| [`manager/apps/[id]/[[...path]]`](../../../../apps/web/src/app/manager/apps/%5Bid%5D/%5B%5B...path%5D%5D/page.tsx) | Both | KEEP / INTEGRATE | UX01,03 | store / launcher | WP-01,14 |
| [`manager/bulletin`](../../../../apps/web/src/app/manager/bulletin/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`manager/certificates`](../../../../apps/web/src/app/manager/certificates/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/chat`](../../../../apps/web/src/app/manager/chat/page.tsx) | Both | INTEGRATE | UX11 | assistant | WP-19,20 |
| [`manager/conversations`](../../../../apps/web/src/app/manager/conversations/page.tsx) | Both | INTEGRATE | UX08 | tickets / ticket | WP-09 |
| [`manager/conversations/[id]`](../../../../apps/web/src/app/manager/conversations/%5Bid%5D/page.tsx) | Both | INTEGRATE | UX08 | tickets / ticket | WP-09 |
| [`manager/dashboard`](../../../../apps/web/src/app/manager/dashboard/page.tsx) | Both | IMPROVE | UX02,03 | manager / neutral | WP-08 |
| [`manager/documents`](../../../../apps/web/src/app/manager/documents/page.tsx) | Both | IMPROVE | UX07,13 | knowledge / doc / sandbox | WP-07,11 |
| [`manager/farm-zones`](../../../../apps/web/src/app/manager/farm-zones/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/households`](../../../../apps/web/src/app/manager/households/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`manager/households/[id]`](../../../../apps/web/src/app/manager/households/%5Bid%5D/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`manager/inputs`](../../../../apps/web/src/app/manager/inputs/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/journal-approve`](../../../../apps/web/src/app/manager/journal-approve/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`manager/leaf-prices`](../../../../apps/web/src/app/manager/leaf-prices/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/leaf-tickets`](../../../../apps/web/src/app/manager/leaf-tickets/page.tsx) | Both | KEEP / IMPROVE | UX02 | weigh / tea | WP-13 |
| [`manager/lots`](../../../../apps/web/src/app/manager/lots/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/lots/[lot_code]`](../../../../apps/web/src/app/manager/lots/%5Blot_code%5D/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/lots/[lot_code]/labels`](../../../../apps/web/src/app/manager/lots/%5Blot_code%5D/labels/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/lots/from-batches`](../../../../apps/web/src/app/manager/lots/from-batches/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/members`](../../../../apps/web/src/app/manager/members/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`manager/notifications`](../../../../apps/web/src/app/manager/notifications/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`manager/partner-map`](../../../../apps/web/src/app/manager/partner-map/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/partners`](../../../../apps/web/src/app/manager/partners/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/pesticides`](../../../../apps/web/src/app/manager/pesticides/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/processing`](../../../../apps/web/src/app/manager/processing/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/processing/[id]`](../../../../apps/web/src/app/manager/processing/%5Bid%5D/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/profile`](../../../../apps/web/src/app/manager/profile/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`manager/reports`](../../../../apps/web/src/app/manager/reports/page.tsx) | Both | IMPROVE | UX10 | reports / metrics | WP-16,17,24 |
| [`manager/reports/view`](../../../../apps/web/src/app/manager/reports/view/page.tsx) | Both | IMPROVE | UX10 | reports / metrics | WP-16,17,24 |
| [`manager/sales`](../../../../apps/web/src/app/manager/sales/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/sales/[id]`](../../../../apps/web/src/app/manager/sales/%5Bid%5D/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/sales/new`](../../../../apps/web/src/app/manager/sales/new/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/schedule`](../../../../apps/web/src/app/manager/schedule/page.tsx) | Both | KEEP / INTEGRATE | UX02,06 | calendar / role home | WP-06,08,13 |
| [`manager/settlements`](../../../../apps/web/src/app/manager/settlements/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`manager/settlements/[id]`](../../../../apps/web/src/app/manager/settlements/%5Bid%5D/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`manager/settlements/[id]/slip/[lineId]`](../../../../apps/web/src/app/manager/settlements/%5Bid%5D/slip/%5BlineId%5D/page.tsx) | Both | KEEP / IMPROVE | UX02 | settle / money | WP-13 |
| [`manager/tasks`](https://github.com/maiychrus25/OpenCoop-DX-OS/blob/0209a50a6d3339ab69e535b57a8da33923558bcf/apps/web/src/app/manager/tasks/page.tsx) | Core only | INTEGRATE | UX06 | work / task detail | WP-05,06 |
| [`manager/zalo`](../../../../apps/web/src/app/manager/zalo/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`manager/zones`](../../../../apps/web/src/app/manager/zones/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/ai`](../../../../apps/web/src/app/officer/ai/page.tsx) | Both | IMPROVE | UX11 | ai / agent / trace | WP-19,20,21 |
| [`officer/ai/settings`](../../../../apps/web/src/app/officer/ai/settings/page.tsx) | Both | KEEP / VERIFY | UX11 | ai / agent / trace | WP-19,20,21 |
| [`officer/apps/[id]/[[...path]]`](../../../../apps/web/src/app/officer/apps/%5Bid%5D/%5B%5B...path%5D%5D/page.tsx) | Both | KEEP / INTEGRATE | UX01,03 | store / launcher | WP-01,14 |
| [`officer/bulletin`](../../../../apps/web/src/app/officer/bulletin/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`officer/certificates`](../../../../apps/web/src/app/officer/certificates/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/chat`](../../../../apps/web/src/app/officer/chat/page.tsx) | Both | INTEGRATE | UX11 | assistant | WP-19,20 |
| [`officer/conversations`](../../../../apps/web/src/app/officer/conversations/page.tsx) | Both | INTEGRATE | UX08 | tickets / ticket | WP-09 |
| [`officer/conversations/[id]`](../../../../apps/web/src/app/officer/conversations/%5Bid%5D/page.tsx) | Both | INTEGRATE | UX08 | tickets / ticket | WP-09 |
| [`officer/dashboard`](../../../../apps/web/src/app/officer/dashboard/page.tsx) | Both | IMPROVE | UX02 | officer | WP-08 |
| [`officer/diseases`](../../../../apps/web/src/app/officer/diseases/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`officer/diseases/[id]`](../../../../apps/web/src/app/officer/diseases/%5Bid%5D/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`officer/documents`](../../../../apps/web/src/app/officer/documents/page.tsx) | Both | IMPROVE | UX07,13 | knowledge / doc / sandbox | WP-07,11 |
| [`officer/farm-zones`](../../../../apps/web/src/app/officer/farm-zones/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/farm-zones/setup`](../../../../apps/web/src/app/officer/farm-zones/setup/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/households`](../../../../apps/web/src/app/officer/households/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`officer/households/[id]`](../../../../apps/web/src/app/officer/households/%5Bid%5D/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`officer/households/[id]/soil-health`](../../../../apps/web/src/app/officer/households/%5Bid%5D/soil-health/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`officer/journal`](../../../../apps/web/src/app/officer/journal/page.tsx) | Both | KEEP / IMPROVE | UX02 | journal / assistant | WP-13 |
| [`officer/lots`](../../../../apps/web/src/app/officer/lots/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/lots/[lot_code]/labels`](../../../../apps/web/src/app/officer/lots/%5Blot_code%5D/labels/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/lots/from-batches`](../../../../apps/web/src/app/officer/lots/from-batches/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/notifications`](../../../../apps/web/src/app/officer/notifications/page.tsx) | Both | INTEGRATE | UX01,02 | notify / home | WP-08,09 |
| [`officer/pesticides`](../../../../apps/web/src/app/officer/pesticides/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/processing`](../../../../apps/web/src/app/officer/processing/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/processing/[id]`](../../../../apps/web/src/app/officer/processing/%5Bid%5D/page.tsx) | Both | KEEP | UX02 | OpenTea hiện hữu / không vẽ lại | WP-13 |
| [`officer/profile`](../../../../apps/web/src/app/officer/profile/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`officer/schedule`](../../../../apps/web/src/app/officer/schedule/page.tsx) | Both | KEEP / INTEGRATE | UX02,06 | calendar / role home | WP-06,08,13 |
| [`officer/tasks`](https://github.com/maiychrus25/OpenCoop-DX-OS/blob/0209a50a6d3339ab69e535b57a8da33923558bcf/apps/web/src/app/officer/tasks/page.tsx) | Core only | INTEGRATE | UX06 | work / task detail | WP-05,06 |
| [`platform`](../../../../apps/web/src/app/platform/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`platform/account`](../../../../apps/web/src/app/platform/account/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`platform/htx/[code]/ai`](../../../../apps/web/src/app/platform/htx/%5Bcode%5D/ai/page.tsx) | Both | IMPROVE | UX11 | ai / agent / trace | WP-19,20,21 |
| [`platform/pesticides`](../../../../apps/web/src/app/platform/pesticides/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`platform/zalo`](../../../../apps/web/src/app/platform/zalo/page.tsx) | Both | KEEP / IMPROVE | UX01 | org / admin | WP-01,05,22,23 |
| [`q/[lot_code]`](../../../../apps/web/src/app/q/%5Blot_code%5D/page.tsx) | Both | KEEP | — | Ngoài redesign v1.0 | WP-13,22 |
| [`telegram/open`](../../../../apps/web/src/app/telegram/open/page.tsx) | Both | KEEP / VERIFY | UX01 | shell / auth state | WP-01,22 |
| [`unauthorized`](../../../../apps/web/src/app/unauthorized/page.tsx) | Both | KEEP / VERIFY | UX01 | shell / auth state | WP-01,22 |

## Shell, overlay, dynamic app

Không tính các component này là page route riêng: `WorkspaceShell.tsx`, `WorkspaceApps.tsx`, `WorkspaceOverlays.tsx`, `LockScreen.tsx`, `WorkspaceIcons.tsx`, `workspace-app-catalog.ts`, `workspace-prefs.ts` và CSS Modules tương ứng. Catalog hiện ánh xạ route menu theo vai trò, `tea-core` vào OpenTea, `/apps/[id]` vào plugin; notes là tiện ích local, một số app demo có windowId khi không có menu server. Giữ system bar, Dock, launcher, Spotlight, cửa sổ, theme và lock screen; nối role home và backend thật; không biến local decision/install demo thành transaction. Lock screen demo không phải xác thực lại.

20 manifest `miniapps/*/app.yaml` ở Workspace baseline: coop-finance, coop-ledger, custom-books, dragon-fruit, farm-supply, hello-node, hello, htx-dashboard, hub-mobile, leaf-purchase, lychee-orchard, ocop-dossier, org-erp, org-hrm, rice-coop, shrimp-farm, tea-cupping, tea-shop, tea-tour, workshop-hygiene. Mini-app internals cần kiểm kê manifest và route nội bộ ở release candidate; không suy ra đã cài hoặc đã chạy từ manifest. Ngoài Quick Win, giữ nguyên; không mở rộng nghiệp vụ các ngành khác hoặc dựng một ERP/HRM mới trong đợt thiết kế này.

## Route mới logic (chưa duyệt API/route vật lý)

HPDI Core, My Work/Notes/Calendar liên kết, Ticket generic, metric/provenance/quality, DX Journey và DX-Lab là view logic. Trước khi tạo route mới, Tech Lead phải rà HEAD để tái sử dụng route/feature hiện có. Sử dụng routing và role guard của repo, không sao chép prototype thành ứng dụng độc lập. Chi tiết mapping tại `02-Screen-Specifications.md`.

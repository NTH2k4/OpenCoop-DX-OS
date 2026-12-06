<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

<!-- REUSE-IgnoreStart -->

# Wave 5 — Phân rã công việc & Giao làn Dev (`integrate/wave5`)

- **Ngày khóa kế hoạch:** 2026-12-04
- **Nhánh tích hợp Core:** `integrate/wave5` (mở từ `integrate/wave4` sau khi hợp nhất xong 3 PR Core Wave 4 — **TUYỆT ĐỐI KHÔNG mở PR vào `main`**!)
- **Nhánh tích hợp UI:** `integrate/wave5-ui` trong repo `maiychrus25/OpenCoop-UI-Workspace` (mở từ `integrate/wave4-ui`)
- **Mốc migration Prisma Wave 5 (`071000..074000`):** Nối tiếp tuyệt đối sau Wave 4 (`061000..063500` trong [wave4/PR-breakdown.md](../wave4/PR-breakdown.md)) để 4 làn Dev Claude **không bao giờ đụng số thứ tự migration**.

---

## 0. Nguyên tắc Bắt buộc (Áp dụng cho MỌI PR Wave 5)

1. **Không chạm `main`:** Core PR mở vào `integrate/wave5`; UI PR mở vào `integrate/wave5-ui`.
2. **Bảo toàn 9 nguyên tắc PO ([PO-decision-2026-12-04.md](../wave3/PO-decision-2026-12-04.md)):**
   - Không bật tính năng nhạy cảm (`DXOS_HPDI_ASSESSMENT`, `DXOS_DATA_LIFECYCLE`, `DXOS_DOC_CLASSIFICATION`, `DXOS_EXTERNAL_LLM`, `DXOS_MONEY_STEP_UP`) mặc định; mọi cờ mới mặc định **TẮT**.
   - `humanRequest: true` hoặc `origin: 'user'` không bao giờ tính vào tỷ lệ chấp nhận AI.
   - `hpdi-mini@1.0.0` luôn gắn nhãn `"Mức HPDI-Mini (tự đánh giá)"`, `isOfficialScore: false`, không gọi tắt là DTI quốc gia hay trộn với Vitality.
   - File chưa phân loại = `CONFIDENTIAL`, không vào RAG / LLM ngoài.
3. **Tuân thủ 5 file ratchet toàn repo** (xem §3 [wave4/PR-breakdown.md:54-68](../wave4/PR-breakdown.md#L54-L68)):
   - `apps/web/prisma/schema.prisma` (`@@schema("core")`), `docs/database-schema.md`, `core-model-access.test.ts` (giữ `RECORDED_CALL_SITES = 27`), `platform/tests/test_workflow_schema_names.py` (cập nhật `len(moved_tables())`), `route-guards.test.ts`.
   - Mọi file mới gắn header `SPDX-License-Identifier: MIT`.

---

## 1. Phần A — Hạng mục `em` (Antigravity) ĐÃ Hoàn thành cho Wave 5

Các phần nhẹ, CLI/ops, và đặc tả nền của Wave 5 đã được dựng sẵn để 4 làn Dev Claude chạy song song ngay:

| Task ID | Hạng mục đã hoàn tất | Bằng chứng trong repo (`integrate/wave4` @ `12443e738`) |
|---|---|---|
| `WP11-02` | Trình quản lý sandbox cô lập (`synthetic`, khóa 6 kênh outbound, seed idempotent, reset không chạm tenant khác) | [sandbox.py](../../../platform/cli/dxos_cli/sandbox.py), [sandbox-env.sh](../../../scripts/sandbox-env.sh), [test_sandbox_env.py](../../../platform/cli/tests/test_sandbox_env.py), [__main__.py](../../../platform/cli/dxos_cli/__main__.py) |
| `WP07-03` | Công cụ export tenant theo quyền + manifest SHA-256 + kiểm tra phục hồi sandbox | [tenant-export-bundle.ts](../../../apps/web/src/domain/export/tenant-export-bundle.ts), [tenant-export-bundle.test.ts](../../../apps/web/src/__tests__/domain/export/tenant-export-bundle.test.ts), [tenant_export.py](../../../platform/cli/dxos_cli/tenant_export.py), [test_tenant_export.py](../../../platform/cli/tests/test_tenant_export.py) |
| `WP23-03` | Kế hoạch thu hồi 5 bề mặt truy cập + kiểm tra 0 tác vụ mồ côi + Legal Hold guard + 5 kịch bản Tabletop | [offboarding-plan.ts](../../../apps/web/src/domain/governance/offboarding-plan.ts), [offboard-tenant.sh](../../../scripts/offboard-tenant.sh), [test_offboard_tenant.py](../../../platform/tests/test_offboard_tenant.py), [WP23-03-offboarding-and-incident-tabletop.md](./WP23-03-offboarding-and-incident-tabletop.md) |
| `WP20-01` | Kiểm kê & phân loại Deterministic / ML / LLM + provenance/consent/train-test/release gate + `abstain` | [WP20-01-deterministic-ml-llm-inventory.md](./WP20-01-deterministic-ml-llm-inventory.md) |
| `WP21-01` | Taxonomy outcome/error, tách `approval` ≠ `outcome`, cost-per-outcome, preflight budget fail-safe | [WP21-01-agent-outcome-taxonomy-and-budget-spec.md](./WP21-01-agent-outcome-taxonomy-and-budget-spec.md) |
| `WP09-01`, `WP17-01` *(spec)* | Đặc tả kiến trúc Care/Ticket/StaffTask (`WP09-01`) & Data Quality (`WP17-01`) chuẩn bị song song cho Wave 5 Dev 1 & Dev 2 | Triển khai đồng thời trên nhánh spec song song; Dev 1 & Dev 2 đọc bản spec đã merge trên `integrate/wave5` trước khi viết migration |

---

## 2. Phần B — Phân chia 16 Hạng mục Nặng cho 4 Làn Claude Dev (`integrate/wave5`)

> **Kiểm đếm nhiệm vụ Wave 5:** Gồm **13 Task ID độc quyền** (`WP12-02`, `WP12-03`, `WP12-04`, `WP09-02`, `WP16-04`, `WP17-02`, `WP17-03`, `WP19-02`, `WP19-03`, `WP21-02`, `WP03-03`, `WP03-04`, `WP03-05`) cộng **2 phần triển khai nối tiếp từ spec** (`WP09-01` BE/state machine, `WP17-01` DQ rule schema) và **1 tách lớp Core/UI của `WP03-03`** -> tổng cộng **16 hạng mục thực thi trên 4 làn**.

| Làn Dev | Repo & Nhánh PR | Nhiệm vụ (`Task ID`) | Mốc Migration Dự Phòng (không trùng) | Phạm vi Trọng tâm & Tiêu chí Chấp nhận | Cổng / Nhãn |
|---|---|---|---|---|---|
| **Claude Dev 1** | Core (`integrate/wave5` -> `feat/w5-workflow-and-care`) | `WP12-02`, `WP12-03`, `WP12-04`, `WP09-01/02` | `20261204071000_workflow_outbox_dlq_and_care_ticket_link` | 1. **Outbox, Idempotency, DLQ & Chaos (`WP12-02`, `WP12-04`):** Dùng lại `core.outbox`; thêm `correlation_id`, biên idempotency, retry/DLQ/triage + metrics; chaos tests qua nửa đêm (UTC+7), process kill, duplicate delivery, timeout, partial delivery & tenant isolation; **không hứa exactly-once nếu chưa chứng minh**.<br>2. **Màn hình Runs/Error & Draft-only Editor (`WP12-03`):** Xem lịch sử runs/lỗi/phiên bản; giữ workflow editor ở chế độ **draft-only** (chặn mọi đường publish trực tiếp nếu chưa có ADR engine).<br>3. **Care → Ticket → StaffTask (`WP09-01/02`):** Thực thi state machine hợp nhất `conversation -> care_ticket -> staff_task` với close evidence, lịch SLA, feedback/CSAT event (missing ≠ 0 sao), opt-out consent, idempotency; từ chối sai vai/sai transition. | **RELIABILITY, SECURITY** (`QA-PF-09`, `16`, `25`, `30`, `31`, `32`) |
| **Claude Dev 2** | Core (`integrate/wave5` -> `feat/w5-data-quality`) | `WP16-04`, `WP17-01/02`, `WP17-03` | `20261204072000_dq_quarantine_and_immutable_snapshots` | 1. **Contract Tests Metric Registry (`WP16-04`):** Kiểm tra hợp đồng plugin/nguồn, đơn vị/tiền tệ (`VND`, `kg`), timezone UTC+7, `methodVersion`, old-reader backward compatibility và cô lập `htx_profile_id` (UI và AI đọc cùng 1 số).<br>2. **DQ Engine, Quarantine & Immutable Snapshots (`WP17-01/02`):** Đánh giá completeness/freshness/validity; phân biệt rạch ròi `missing / zero / error / not_applicable / stale`; bảng quarantine + hàng đợi remediation + provenance metadata + snapshot kỳ bất biến (cấm ghi đè kỳ cũ, mọi chỉnh sửa có audit).<br>3. **DQ Badges, Drill-Through & Replay Tests (`WP17-03`):** API/UI badge chất lượng dữ liệu (`source`, `version`, `as-of`, `coverage`), drill-through theo quyền (nguồn không có quyền bị redact), test replay & snapshot. | **METRIC, DATA** (`QA-PF-11`, `12`, `35`, `39`, `40`, `41`, `43`) |
| **Claude Dev 3** | Core (`integrate/wave5` -> `feat/w5-ai-safety-and-telemetry`) | `WP19-02`, `WP19-03`, `WP21-02` | `20261204073000_agent_registry_correlation_and_outcomes` | 1. **Agent Registry 5 RÕ, Allowlist & Correlation (`WP19-02`):** Bảng/registry 5 RÕ (`owner`, `profile_version`, `role`, `retrieval_scope`, `allowed_kinds[]`); chặn `CreateProposalUseCase` nếu agent gọi `kind` ngoài allowlist (trước `ensureAppActions`); bắt buộc `run_id` khớp `agent`; gắn `correlation_id` xuyên suốt 9 bước + `policy_version` trong `StoredPolicy`; tách `session_summarizer` khỏi `assistant`; vá escape `<` ở `session_summarizer` (cùng mẫu `#210`); vá nhánh `markExecuted` lỗi không để treo `approved`; giữ HITL bắt buộc cho `money`/`foodSafety`.<br>2. **Negative Security Suite (`WP19-03`):** Bộ test phủ định: cross-tenant retrieval, prompt injection qua fence (A11/summarizer/A13), action ngoài allowlist, plugin khai thiếu `money`/`foodSafety`, `markExecuted` lỗi, `U10` pass, tắt khẩn cấp.<br>3. **Outcome Telemetry & Preflight Budget Fail-Safe (`WP21-02`):** Hiện thực [WP21-01](./WP21-01-agent-outcome-taxonomy-and-budget-spec.md): tách `execution_status` vs `outcome_status`, lọc bỏ `origin='user'` & `humanRequest=true` khỏi AI acceptance, tách `BudgetLevel` (`unknown_error` vs `unconfigured`), preflight reservation + chống double-count `PATCH /runs/[id]`, cảnh báo `80%`/`100%`/spike, và ghi cost-per-outcome vào Metric Registry. | **SECURITY, AI, MONEY** (`QA-PF-14`, `45`, `46`, `47`, `50`, `51`, `52`) |
| **Claude Dev 4** | Core (`WP03-03` BE) + UI Workspace (`integrate/wave5-ui` -> `WP03-03`, `WP03-04`, `WP03-05`) | `WP03-03`, `WP03-04`, `WP03-05` | `20261204074000_core_hpdi_mini_assessments` | 1. **Core Assessment Domain & Mini-DTI (`WP03-03`):** Dùng lại module đã có [hpdi-mini.ts](../../../apps/web/src/domain/hpdi/hpdi-mini.ts) (`hpdi-mini@1.0.0`, `hpdi-formula@1.0.0`, `DataProvenance`) phía sau cờ **`DXOS_HPDI_ASSESSMENT`** (mặc định TẮT); migration additive `core.assessments` & `core.assessment_snapshots` bất biến; unit tests `HP01–HP10` xanh; missing/error không thành `0`; tenant guard chặt.<br>2. **Core Neutral Card, Assessment Wizard & Radar (`WP03-04`):** Card trung tính 0-plugin (không gọi `tea` query khi 0 plugin); wizard tự đánh giá Mini-DTI + 360 review; radar đúng trần `H:100, P:30, D:30, I:30`; hiển thị source/coverage & nhãn `"Mức HPDI-Mini (tự đánh giá)"`; giữ chỉ số chè cũ [hpdi-maturity.ts](../../../apps/web/src/domain/hpdi/hpdi-maturity.ts) dưới tên riêng, không trộn lẫn.<br>3. **Regression Golden Fixtures (`WP03-05`):** Regression snapshot, export, permission, 0-plugin vs `tea`, `U01/U09/HP01–HP10` pass trên candidate; **không bật Full DTI quốc gia** nếu rubric chưa duyệt. | **METRIC, UIUX** + Mobile 390 Sáng/Tối (`QA-PF-01`, `02`, `07`) |


<!-- REUSE-IgnoreEnd -->

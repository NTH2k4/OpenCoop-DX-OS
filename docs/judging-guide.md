<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->
# Hướng dẫn Chấm thi OLP PMNM 2026 & Đối chiếu Proof of Freedom (PoF)

> **Phiên bản đối chiếu:** `2.0.0` (số trong `apps/web/package.json`; tag `v2.0.0` chỉ tồn tại sau khi phát hành), nội dung ở mục `[2.0.0]` của [CHANGELOG.md](../CHANGELOG.md) · **OpenCoop DX-OS**.  
> **Đề thi:** Xây dựng Hệ điều hành Chuyển đổi số bằng Công nghệ Lõi nguồn mở (**DX-OS Open-Core**) — OLP Phần mềm Nguồn mở 2026 (VAIP / VFOSSA).

Tài liệu này giúp Ban Giám khảo kiểm chứng trong **5 phút** toàn bộ **6 tiêu chí Proof of Freedom (50 điểm)**, **4 nguyên lý kỹ thuật DX-OS của TS. Tạ Tuấn Anh** bằng lệnh chạy thực tế, cùng bảng phân tách giấy phép **Lõi 100% OSI** với thành phần tùy chọn. Kịch bản trình diễn trực tiếp 12 phút và bộ Q&A nằm tại [demo-and-qa.md](./demo-and-qa.md).

---

## 1. Tóm tắt kiến trúc 3 tầng trong 60 giây

- **Giao diện — Workspace OS:** giao diện web của hệ thống là một "hệ điều hành màn hình" (`apps/web/src/components/layout/WorkspaceShell/`, được `AppShell` gắn vào các trang `/manager`, `/officer`, `/accountant`, `/farmer`): màn khóa, Dock, trình khởi chạy, tìm kiếm nhanh và cửa sổ ứng dụng cho từng vai trò. Mô tả phạm vi và điểm móc nằm ở [workspace-layer.md](./workspace-layer.md); quyết định tổ chức mã ở [ADR 0007](./adr/0007-core-upstream-workspace-downstream.md) (một phần đã được thay thế, xem ghi chú cuối ADR).
- **Tầng 1 — Lõi Open-Core (100% OSI):** Keycloak 24 (OIDC, đa vai trò), Apache APISIX (cổng Fail-Closed + HMAC), PostgreSQL 16 (`core.*`, PostGIS, pgvector) + Hasura RLS theo `htx_code`, `dxos-outbox` (Go Event Bus), `audit.events` (chuỗi băm SHA-256 chống sửa xóa), SeaweedFS + ClamAV quét mã độc, telemetry MQTT/NGSI-LD, `/api/internal/app-core/*`, SDK `dxos-cli` (**Go / Python / Node**) và AI Command Center v2 (Ollama `qwen2.5:0.5b` + `A7` hội thoại theo schema).
- **Tầng 2 — 3 Ứng dụng ngang (Luật HTX 2023):** `custom-books` (sổ tự tạo không cần lập trình), `coop-finance` (tài chính & quyết toán `FOR UPDATE`), `coop-ledger` (sổ cái xã viên chỉ ghi thêm + VietQR).
- **Tầng 3 — 5 Ngành dọc (các plugin cắm/rút qua `./dxos install` & `app.yaml`, không sửa Lõi):**
  - Ngành chè (HTX Chè Tân Cương · `TC`): `tea-core` **không phải plugin** (không có `miniapps/tea-core`): đó là gói ngành chè bật theo từng HTX trong ứng dụng web (`enabled_packs`, công tắc ở `apps/web/src/app/platform/_components/HtxPackSwitch.tsx`), chưa tách thành package riêng (xem mục 5). Các plugin của ngành chè là `ocop-dossier`, `tea-cupping`, `workshop-hygiene`, `tea-shop`, `tea-tour`.
  - `shrimp-farm` — **Go `FROM scratch`** + MQTT oxy hòa tan (HTX Tôm Sóc Trăng · `ST`).
  - `lychee-orchard` — **Go `FROM scratch`** + khóa cách ly PHI & chiếu xạ xuất khẩu Mỹ (HTX Vải Lục Ngạn · `LN`).
  - `rice-coop` — **Go `FROM scratch`** + đo ngập-khô xen kẽ AWD & mốc sinh trưởng (HTX Lúa Mỹ Xuyên · `MX`).
  - `dragon-fruit` — **Go `FROM scratch`** + kiểm tra PHI đa thị trường & kho lạnh (HTX Thanh long Bình Thuận · `BT`).
- **Plugin dùng chung cho tổ chức (không thuộc một ngành):** `org-hrm` (phòng ban, danh bạ nhân sự) và `org-erp` (tài sản tổ chức, tem QR kiểm kê), cùng hai app mẫu `hello`, `hello-node`. Tổng cộng cây có 20 thư mục `miniapps/*/app.yaml` (`ls miniapps/*/app.yaml`): 3 app ngang, 4 plugin ngành dọc ngoài chè (`shrimp-farm`, `lychee-orchard`, `rice-coop`, `dragon-fruit`), 5 plugin chè, 2 plugin tổ chức, 2 app mẫu và 4 app `leaf-purchase`, `farm-supply`, `htx-dashboard`, `hub-mobile` đã đóng băng (xem [README.md](../README.md), mục Mini-app).

---

## 2. Bảng đối chiếu 6 tiêu chí Proof of Freedom (PoF — 50 điểm)

| TT | Tiêu chí PoF (Thang 50đ) | Bằng chứng | Minh chứng cụ thể trong kho & lệnh kiểm tra |
|---|---|---|---|
| **1** | **Quản lý mã nguồn công khai trên Internet** (5đ) | Có trong kho | Kho GitHub `maiychrus25/OpenCoop-DX-OS` (phải ở chế độ công khai khi chấm: kiểm tra bằng cách mở kho không đăng nhập), lịch sử commit và các tag phát hành `v1.*` (`git tag -l 'v1.*'`, từ `v1.2.0` đến `v1.46.0`), workflow CI Quality Gate khai báo trong `.github/workflows/ci.yml`. |
| **2** | **Giấy phép PMMN chuẩn OSI & header từng tệp** (10đ) | Có trong kho | Giấy phép chính [MIT](../LICENSE); toàn văn các giấy phép dùng trong cây nằm trong `LICENSES/`; **REUSE 3.3** ([REUSE.toml](../REUSE.toml): tệp không ghi được header được khai báo ở đây) kèm job `REUSE & Secret Scan` trong CI: `fsfe/reuse-action` (REUSE.toml phủ `**` nên bước này không bắt được tệp thiếu header), `python3 scripts/license-header-check.py` (bắt tệp nguồn không tự ghi giấy phép) và `gitleaks`; thành phần bên thứ ba không do dự án viết (phông chữ, Gradle wrapper...) và nguồn gốc của chúng nằm ở [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). Phần lõi 100% OSI (xem mục 4). |
| **3** | **Có bản phát hành (Release) làm sản phẩm dự thi** (5đ) | Quy trình có trong kho; bản dự thi: sau khi phát hành | Lịch sử phát hành đến **`v1.46.0`**, bản dự thi là **`2.0.0`** (tag `v2.0.0`, chỉ có sau khi phát hành) ([CHANGELOG.md](../CHANGELOG.md)); `.github/workflows/release.yml` đóng gói hai tệp `opencoop-dx-os-<số phiên bản>-source.tar.gz` (mã nguồn) và `opencoop-dx-os-<số phiên bản>-deploy.tar.gz` (gói triển khai) bằng `scripts/package-release.sh`, kèm `SHA256SUMS`, đẩy Docker image lên GHCR và ghi SBOM SPDX của mã nguồn (`scripts/sbom.sh`) vào bộ tệp phát hành. Chạy image dựng sẵn bằng `make demo-up OPENTEA_VERSION=<số phiên bản>`. Tag, image và SBOM của **bản phát hành dự thi** chỉ tồn tại sau khi phát hành: kiểm tra trên trang [GitHub Releases](https://github.com/maiychrus25/OpenCoop-DX-OS/releases). |
| **4** | **Cài đặt và biên dịch từ mã nguồn** (10đ) | Có trong kho | Khởi chạy toàn bộ từ mã nguồn bằng [Makefile](../Makefile) (`make platform-up && make web-up`, các bước đầy đủ ở mục "Bắt đầu nhanh" của [README.md](../README.md) và [dev-setup.md](./dev-setup.md)), mẫu biến môi trường [`.env.example`](../.env.example) và `docker/.env.local.example`, Dockerfile cho từng service và plugin (plugin Go dựng từ `FROM scratch`). Máy chủ chỉ cần Docker Compose, `make`, `bash`, `git`, `curl`; không cần Node.js hay Python để dựng stack. Workflow `.github/workflows/release-acceptance.yml` dựng các image từ chính commit đang kiểm và chạy stack phát hành (mô tả ở [dev-setup.md](./dev-setup.md)); việc dựng từ mã nguồn mất nhiều phút và nhiều GB tải về nên không nằm trong 5 phút chấm, và không có trong bộ lệnh ở mục 3. |
| **5** | **Quản lý thư viện & không đóng gói độc quyền** (10đ) | Có trong kho | Phụ thuộc cài từ package manager và khai báo trong manifest (`package.json` + `package-lock.json`, `requirements*.txt`, `go.mod` + `go.sum`, ...); danh mục phiên bản & giấy phép tại [DEPENDENCIES.md](../DEPENDENCIES.md), được giữ khớp với manifest bằng `python3 scripts/check-dependencies-doc.py` (chạy trong CI); phần không phải thư viện tải khi dựng (phông chữ, Gradle wrapper) ở [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md); SBOM bằng `bash scripts/sbom.sh <thư mục>`; model huấn luyện tách khỏi cây mã từ `v1.25.0`, tải ngoài kèm kiểm băm SHA-256 (`models.sha256`, `download-model.sh`). |
| **6** | **Tài liệu & giao tiếp cộng đồng** (10đ) | Có trong kho | Song ngữ [README.md](../README.md) & [README.en.md](../README.en.md) (bản tiếng Anh ngắn hơn), [CHANGELOG.md](../CHANGELOG.md), [CONTRIBUTING.md](../CONTRIBUTING.md), [SECURITY.md](../SECURITY.md), [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md), 8 bản ADR (`ls docs/adr`), [docs/README.md](./README.md) làm mục lục; GitHub Issues/PRs. Kiểm: `bash scripts/validate-structure.sh` (cấu trúc và tên tệp) và `python3 scripts/check-doc-links.py` (mọi liên kết và ảnh tương đối, kể cả `href`/`src` HTML trong Markdown, của các tệp `.md` được git theo dõi, trừ `docs/timelines`, `plans`, `specs`, `masterplan`, trỏ tới tệp hoặc thư mục có trong cây git; phần neo `#...` không được kiểm). |

---

## 3. Kiểm chứng 4 nguyên lý kỹ thuật DX-OS bằng 4 lệnh thật

### Nguyên lý 1: Lõi Headless, 100% OSI, không khóa nhà cung cấp
- **Ý nghĩa:** Lõi chạy độc lập không cần giao diện web và không phụ thuộc thành phần Non-OSI (`n8n` hay LLM ngoài).
- **Lệnh kiểm chứng thật:**
```bash
make up-headless
bash scripts/smoke-test.sh
```
- **Kết quả mong đợi:** `make up-headless` khởi động `postgres`, `keycloak`, `seaweedfs`, `hasura`, `apisix`, `mosquitto`, `dxos-ingest`, `dxos-lifecycle` (không có `web`, `n8n`, `clamav` hay `dxos-outbox`; `n8n` mặc định không được tải). `scripts/smoke-test.sh` chạy `validate-env.sh` và `validate-structure.sh`, kiểm tra `keycloak` và `seaweedfs` (in WARN nếu không trả lời) rồi `web`, `ollama` và `disease-api` (in SKIP nếu chưa chạy).

### Nguyên lý 2: Đa đơn vị (Multi-Tenant RLS) & Zero-Trust Fail-Closed
- **Ý nghĩa:** Mọi dữ liệu cô lập theo `htx_code` từ JWT Keycloak qua Hasura RLS và cổng APISIX (`fail-closed`); bảng lõi nằm ở schema `core`, tách khỏi schema miền `app_tea` và schema từng plugin `app_<sector>`.
- **Lệnh kiểm chứng thật:**
```bash
bash scripts/db-integration.sh --ci      # cần Docker và apps/web/node_modules; dựng một Postgres dùng một lần
pytest platform/tests/test_hasura_farmer_permissions.py platform/tests/test_hasura_accountant_permissions.py
```
- **Kết quả mong đợi:** Lần chạy đầy đủ của `db-integration.sh` (không đưa mẫu tên tệp) chứng minh hai lần chuyển schema (`core`, `app_tea`) đảo ngược được, rồi chạy các bộ kiểm thử Postgres của web, trong đó [`database-layout-postgres.integration.test.ts`](../apps/web/src/__tests__/db/database-layout-postgres.integration.test.ts) kiểm tách schema và trigger kiểm toán `dxos_audit_row`. Hai tệp `pytest` đọc metadata Hasura và kiểm mỗi vai (nông hộ, kế toán, ...) chỉ được đọc dòng của HTX mình. Chạy riêng một bộ: `bash scripts/db-integration.sh database-layout` (không kèm phần chứng minh đảo ngược).

### Nguyên lý 3: Cắm/rút ứng dụng đa ngành qua `app.yaml` & SDK 3 ngôn ngữ — không sửa Lõi
- **Ý nghĩa:** Một ngành dọc mới viết bằng Go, Python hoặc Node.js tự khai báo route, vai trò, migration và dashboard card trong `app.yaml`; `./dxos install` tự cấu hình APISIX/Keycloak/PostgreSQL mà không sửa một dòng mã Lõi.
- **Lệnh kiểm chứng thật:**
```bash
# Cần `jq` và một stack riêng đã chạy: make platform-up, nạp dữ liệu mẫu (npm run seed / make demo-base-seed) và make web-up.
# Script từ chối chạy nếu lychee-orchard hoặc rice-coop đang được cài (ví dụ sau make demo-up, vì nó cài cả hai).
bash platform/tests/smoke-sectors.sh

# Kiểm bộ khởi tạo & kiểm chuẩn SDK 3 ngôn ngữ (Go, Python, Node.js)
pytest platform/cli/tests/test_sdk.py
```
- **Kết quả mong đợi:** `smoke-sectors.sh` kiểm trang và API hộ nông dân của từng HTX (HTX `ST` không có gói ngành nào vẫn đọc/ghi hộ qua đường lõi), cài `lychee-orchard` (`LN`) và `rice-coop` (`MX`), chạy kiểm tra nghiệp vụ + cô lập HTX (`403`/`409`) rồi gỡ từng cái bằng `--purge`. `shrimp-farm` và `dragon-fruit` không được cài bởi script này.

### Nguyên lý 4: Kiểm toán chống sửa xóa SHA-256 & Xưởng AI Agentic có người duyệt
- **Ý nghĩa:** Mọi thao tác trọng yếu ghi chuỗi băm SHA-256 vào `audit.events`; agent chạy trên vùng tin cậy tách biệt chỉ **đề xuất kèm bằng chứng**, không tự ghi dữ liệu nghiệp vụ khi chưa có người bấm duyệt (hoặc chính sách rủi ro thấp được Trưởng HTX bật).
- **Lệnh kiểm chứng thật:**
```bash
# dxos-agent, dxos-telegram và dxos-zalo đã chạy sau make platform-up; sau make stop-extras thì bật lại bằng make up-agent
docker compose -f docker/docker-compose.yml exec dxos-agent python -m dxos_agent --once cross-check --htx TC
```
- **Kết quả mong đợi:** Sinh đề xuất đối soát `A13` (ứng thuốc không nhật ký phun / vượt định mức hái) kèm bằng chứng tại `/manager/ai`, có nút duyệt/từ chối lưu vết kiểm toán, và trang công khai `/q/TC-CHE-A3-001` kiểm chứng chuỗi kiểm toán.

---

## 4. Phân tách minh bạch Giấy phép: Lõi 100% OSI vs Thành phần Tùy chọn

| Nhóm | Thành phần | Giấy phép | Bắt buộc để Lõi chạy? |
|---|---|---|---|
| **Lõi dữ liệu & API** | PostgreSQL 16, pgvector, Hasura 2.51, Apache APISIX 3.19, SeaweedFS 4.50, Keycloak 24 | PostgreSQL License / Apache-2.0 (**OSI**) | **Bắt buộc** |
| **Lõi mở rộng & bảo mật** | PostGIS 3.7, ClamAV 1.4, Mosquitto 2.1, `dxos-outbox`, `dxos-scanner`, `dxos-ingest`, `dxos-cli` | GPL-2.0 / EPL-2.0 / MIT (**OSI**) | **Bắt buộc** (tắt ClamAV/MQTT được ở cấu hình ít RAM) |
| **AI cục bộ trong Lõi** | Ollama 0.40, `qwen2.5:0.5b`, Piper TTS, whisper.cpp, FastAPI `disease-api` | MIT / Apache-2.0 (**OSI**) | Tùy chọn bật hồ sơ AI |
| **Tích hợp ngoài (Non-OSI)** | **n8n** (`workflows/`), API Groq / OpenAI / Anthropic | **Sustainable Use License** (Non-OSI) / Dịch vụ ngoài | **Không bắt buộc** — Lõi và toàn bộ 5 ngành dọc chạy đầy đủ khi không bật `n8n` (mặc định tắt, thuộc profile `workflow`, bật bằng `make up-workflow`; xem [ADR 0008](./adr/0008-n8n-optional-component.md)) và không có API key ngoài |

---

## 5. Minh bạch giới hạn hiện tại

Để Giám khảo đánh giá sát thực tế vận hành, đội thi ghi rõ các giới hạn đã được lập sổ tại [deviation-register.md](./deviation-register.md) và [dev-setup.md](./dev-setup.md):
1. **Zalo 2 chiều đang khóa an toàn (`ZALO_INBOUND_VERIFIED=false`, `CS_API_VERIFIED=False`):** Do tài liệu webhook chính thức trên `developers.zalo.me` cần xác nhận ký số trực tiếp bằng tài khoản OA thật nên đội không đoán công thức; toàn bộ relay & test đã sẵn sàng và trả `503` an toàn khi cờ chưa bật.
2. **Tách schema `app_tea` đã xong ở PostgreSQL (`v1.31.0`):** lúc đó 8 bảng lõi được chuyển sang `core` và 28 bảng chè sang `app_tea`; từ đó `core` có thêm bảng, nên số hiện tại lấy từ [`database-layout-postgres.integration.test.ts`](../apps/web/src/__tests__/db/database-layout-postgres.integration.test.ts) (28 bảng `app_tea`). `scripts/db-integration.sh` chứng minh việc chuyển hai lần đảo ngược được. Lõi vẫn mang miền chè; tách `tea-core` thành package không phụ thuộc `app_tea` và tổng quát hóa bộ chỉ số H-P-D-I cho HTX không trồng chè là hướng của [product-roadmap-v2.md](./product-roadmap-v2.md), chưa được ghi là hoàn tất.
3. **Chỉ một phần thay đổi của `2.0.0` (so với `1.46.0`) nằm sau công tắc.** Mục `[2.0.0]` của [CHANGELOG.md](../CHANGELOG.md) là nguồn. Sau công tắc `DXOS_*` (compose truyền xuống `web` và dịch vụ liên quan; mặc định tắt) có: `DXOS_TWO_PERSON_MONEY`, `DXOS_DOC_LIFECYCLE`, `DXOS_DOC_CLASSIFICATION`, `DXOS_MONEY_STEP_UP`, `DXOS_HPDI_ASSESSMENT`, `DXOS_REJECTION_AUDIT` và các công tắc màn hình Wave 6 (`DXOS_ACTION_HUB`, `DXOS_QUICK_NOTES`, `DXOS_DX_JOURNEY`, `DXOS_CARE_TICKETS`, `DXOS_ANOMALY_DRILLDOWN`, `DXOS_SOP_LINK`, `DXOS_STAFF_TASK_HANDOVER`, `DXOS_WORKSPACE_ENTITY_SEARCH`), `DXOS_EXTERNAL_LLM`. **Không** nằm sau công tắc, nên có mặt trên mọi cài mới: giao diện Workspace OS (`AppShell` dùng `WorkspaceShell` cho mọi vai trừ `platform_admin`), luồng đăng nhập bắt mã dùng một lần cho `platform_admin`/`manager`/`accountant` (#262), quy tắc mật khẩu của tài khoản nhân viên (#267), số điện thoại duy nhất theo từng HTX (#286), link tải tài liệu sống 900 giây và tải lên bằng POST policy (#260), sửa trang công khai `/htx/<mã>` (#257) và che tên người trong gói bằng chứng (#258). Muốn biết một thay đổi cụ thể có công tắc hay không: mục tương ứng trong `[2.0.0]`.
4. **Lịch sử `.git` còn các commit trước `v1.25.0`** từng lưu trọng số mô hình nhận diện bệnh; từ `v1.25.0` mô hình đã tách khỏi cây mã (`download-model.sh` + SHA-256) và ảnh runtime các ngành mới (`Go FROM scratch`) chỉ vài MB. Kích thước chính xác của `.git` không được ghi ở đây vì không đo lại cho bản này.
5. **Tài liệu này không thay thế việc chạy lệnh:** các lệnh ở mục 3 cần Docker và stack đang chạy (trừ `pytest`); kết quả mong đợi ghi theo mã nguồn, chưa được chạy lại cho riêng tài liệu này.

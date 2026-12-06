<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->
# Hướng dẫn Đóng góp (Contributing Guide)

Chào mừng bạn đến với **OpenCoop DX-OS**! Chúng tôi rất vui vì bạn quan tâm và muốn đóng góp cho dự án — một hệ điều hành số nông nghiệp phục vụ các Hợp tác xã (HTX) tại Việt Nam.

Để quá trình cộng tác diễn ra trơn tru, vui lòng đọc kỹ các quy tắc dưới đây trước khi gửi Pull Request (PR).

---

## 1. Triết lý Thiết kế

Trước khi code, hãy chắc chắn bạn đã đọc qua các tài liệu cốt lõi của dự án:

| Tài liệu | Đọc để làm gì |
|-----------|---------------|
| **[project-context.md](./docs/project-context.md)** | Nắm rõ tầm nhìn, tech stack, kiến trúc tổng quan (~200 dòng) |
| **[rules-and-limits.md](./docs/rules-and-limits.md)** | Invariants, business rules, coding standards — bắt buộc |
| **[AGENTS.md](./AGENTS.md)** | Rules cho AI agents và developers — architecture, naming, security |
| **[database-schema.md](./docs/database-schema.md)** | Cấu trúc database (khi làm task liên quan DB) |
| **[api-contract.md](./docs/api-contract.md)** | API endpoint specs (khi làm task liên quan API) |
| **[DESIGN.md](./DESIGN.md)** | Design tokens, component patterns (khi làm task FE/UI) |

> **Quy tắc vàng:** OpenCoop DX-OS tuân thủ 100% mã nguồn mở (MNM) ở phần lõi; thành phần tuỳ chọn không phải OSI (n8n) được tách riêng và mặc định tắt ([ADR 0008](./docs/adr/0008-n8n-optional-component.md)). Không sử dụng API keys trả phí, không bundle binary proprietary, không hardcode credentials.

---

## 2. Quy trình Đóng góp

### 2.1 Bắt đầu

1. **Fork repository** về tài khoản cá nhân của bạn.
2. **Clone** repo đã fork về máy:
   ```bash
   git clone https://github.com/<your-username>/OpenCoop-DX-OS.git
   cd OpenCoop-DX-OS
   ```
3. Dựng stack theo phần "Bắt đầu nhanh" của [README.md](./README.md) (cần Docker Compose ≥ 2.24, `make`, `bash`, `git`, `curl`; không cần Node.js hay Python trên máy):
   ```bash
   cp .env.example .env.local
   cp docker/.env.local.example docker/.env.local
   bash download-model.sh
   make platform-up && make web-up
   ```
   Đừng chạy `docker compose up` trần: nó không có migration và không nạp route của mini-app. n8n (thành phần tuỳ chọn) chỉ bật bằng `make up-workflow`. Chi tiết: [docs/dev-setup.md](./docs/dev-setup.md).
4. Chỉ khi cần chạy kiểm thử hoặc lint trên máy (Node.js 20+, Python 3.11+): `cd apps/web && npm install`. Khi chạy `npm run dev` ngoài Docker, đặt `CORE_GATEWAY_URL=http://localhost:9080`, vì `apisix:9081` chỉ truy cập được bên trong mạng Docker. Route của mini-app chỉ khớp ở cổng `9081` (R23), nên trong cách chạy này `/apps/...` trả 404; làm việc với mini-app thì dùng container `web`.

### 2.1a Chạy kiểm thử trước khi gửi PR

```bash
(cd apps/web && npm run check)   # schema, ESLint, TypeScript, contract test, build
(cd apps/web && npm test)        # Jest
pytest platform/tests -q         # kiểm thử platform (cần pip install -r platform/cli/requirements-dev.txt)
bash scripts/validate-structure.sh
python3 scripts/check-doc-links.py   # liên kết và ảnh tương đối trong các tệp .md phải trỏ tới tệp có trong git
python3 scripts/check-dependencies-doc.py   # DEPENDENCIES.md nêu mọi thư viện trực tiếp
```

### 2.1b Báo lỗi và lỗ hổng

- Lỗi và đề xuất: tạo issue tại [GitHub Issues](https://github.com/maiychrus25/OpenCoop-DX-OS/issues).
- Lỗ hổng bảo mật: không mở issue công khai; làm theo [SECURITY.md](./SECURITY.md).
- Nếu thêm hoặc đổi thư viện: cập nhật [DEPENDENCIES.md](./DEPENDENCIES.md) (CI kiểm); nếu thêm tệp không phải do dự án viết (phông chữ, mã sao chép), ghi vào [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md) và giữ giấy phép gốc của nó.

### 2.2 Tạo Branch

Tạo một **branch mới** từ nhánh `main`. Tên branch phải tuân thủ quy tắc:

| Pattern | Dùng khi |
|---------|---------|
| `feat/<issue-number>-slug` | Thêm tính năng mới |
| `fix/<issue-number>-slug` | Sửa bug |
| `docs/<issue-number>-slug` | Cập nhật tài liệu |
| `refactor/<issue-number>-slug` | Tái cấu trúc code không đổi behavior |
| `chore/<issue-number>-slug` | CI/CD, dependencies, config |

**Ví dụ:**
```bash
git checkout -b feat/42-farm-zone-crud
git checkout -b fix/57-leaflet-ssr-hydration
```

### 2.3 Gửi Pull Request

1. Push branch lên repo đã fork của bạn.
2. Tạo **Pull Request** vào nhánh `main` của repo gốc.
3. PR description **phải** chứa:
   - Link đến GitHub Issue: `Closes #N` hoặc `Fixes #N`
   - Mô tả ngắn gọn những gì thay đổi
4. Chờ review — cần tối thiểu **1 approval** để merge.
5. Merge method: **Squash & Merge** only.

---

## 3. Quy ước Commit (Conventional Commits)

Dự án sử dụng chuẩn [Conventional Commits](https://www.conventionalcommits.org/). Mọi commit phải theo định dạng:

```
<type>(<scope>): <subject>
```

| Type | Dùng khi |
|------|---------|
| `feat` | Thêm tính năng mới |
| `fix` | Sửa bug |
| `docs` | Cập nhật tài liệu |
| `refactor` | Tái cấu trúc code (không đổi behavior) |
| `test` | Thêm/sửa test |
| `chore` | Cấu hình CI/CD, dependencies |
| `style` | Format code, không đổi logic |

**Ví dụ commit hợp lệ:**
```
feat(journal): add batch approve endpoint
fix(map): resolve leaflet SSR hydration mismatch
chore(docker): add piper TTS service
docs(arch): update routing table
refactor(lot): extract withdrawal calculation to service
```

---

## 4. Tiêu chuẩn Mã nguồn (Coding Standards)

### 4.1 TypeScript

- `strict: true` — không tắt.
- Không dùng `any` trừ khi có comment giải thích rõ lý do.
- Không dùng `// @ts-ignore` trừ khi truly unavoidable + comment giải thích.
- `noUnusedLocals: true` — xóa import/variable thừa.

### 4.2 Naming Convention

| Loại | Convention | Ví dụ |
|------|-----------|-------|
| Files | `kebab-case.ts` | `parcel-repository.ts` |
| Classes/Types | `PascalCase` | `ParcelCropCycle` |
| Functions/Variables | `camelCase` | `calculateWithdrawal` |
| Constants | `SCREAMING_SNAKE_CASE` | `MAX_UPLOAD_SIZE` |
| DB tables | `snake_case` | `disease_reports` |

### 4.3 Domain Glossary (dùng đúng tên)

| Tiếng Việt | Code name | Không dùng |
|-----------|-----------|-----------|
| Hợp tác xã | `HtxProfile` | cooperative, farm |
| Nông hộ | `Household` | farmer, member |
| Thửa đất | `Parcel` | field, land, plot |
| Vụ mùa | `ParcelCropCycle` | season, cycle |
| Nhật ký canh tác | `JournalEntry` | log, diary, record |
| Lô hàng | `Lot` | batch, shipment |
| Bản tin thị trường | `Bulletin` | report, news |

### 4.4 CSS

- Dùng **Tailwind CSS v4** là primary styling method.
- Design tokens (CSS Custom Properties) trong `src/styles/globals.css`.
- Không inline styles — không dùng `style={{}}`.
- CSS Modules (`.module.css`) được phép cho animation phức tạp hoặc override đặc biệt.

### 4.5 Icons

- **Chỉ dùng** `lucide-react` — không dùng emoji hoặc thư viện icon khác.
- Mọi icon phải có `aria-hidden="true"` (trang trí) hoặc `aria-label` (icon-only button).

### 4.6 License Header

Mọi file mới do dự án viết **phải** tự ghi giấy phép bằng header SPDX. CI có hai kiểm tra khác nhau: `reuse lint` (REUSE 3.3) chỉ chứng minh mọi tệp có bản quyền và giấy phép *đâu đó*, vì [REUSE.toml](./REUSE.toml) phủ `**` nên nó không bắt được tệp thiếu header; `python3 scripts/license-header-check.py` mới chứng minh tệp nguồn tự ghi giấy phép (header SPDX, tệp `.license` bên cạnh, hoặc dòng trong `scripts/license-header-allowlist.txt`). REUSE.toml điền bản quyền và giấy phép cho tệp không ghi được header (ảnh, JSON...) và ghi riêng giấy phép của tệp bên thứ ba. Ví dụ cho `.ts` / `.tsx`:

```typescript
// SPDX-License-Identifier: MIT
// SPDX-FileCopyrightText: 2026 OpenTea Developers
```

Dùng kiểu chú thích đúng với loại tệp (xem một tệp cùng loại bên cạnh). Giấy phép của dự án là [MIT](./LICENSE); văn bản các giấy phép dùng trong cây nằm trong `LICENSES/`. Tệp của bên thứ ba giữ bản quyền và giấy phép gốc của nó.

---

## 5. Kiến trúc (Architecture Rules)

### 5.1 Backend — Hexagonal Architecture

```
PHẢI:
  - Domain layer: chỉ chứa entities, ports (interfaces), value objects
  - Use Cases: nhận dependencies qua constructor injection
  - Route handler: Zod validate -> khởi tạo adapters -> inject -> execute -> return HTTP
  - Infrastructure adapters: implement domain ports

KHÔNG ĐƯỢC:
  - import { prisma } bên trong domain/ folder
  - Business logic bên trong app/api/route.ts
  - Domain service biết về NextResponse, Request, Headers
```

### 5.2 Frontend — Feature-based Architecture

```
PHẢI:
  - Feature components đặt trong _components/ cùng cấp với page.tsx
  - Server Component là default — thêm 'use client' chỉ khi cần
  - Leaflet component PHẢI dynamic import ssr:false

KHÔNG ĐƯỢC:
  - Import component từ feature này sang feature khác trực tiếp
  - Fetch data trong Client Component khi Server Component có thể làm được
```

---

## 6. AI Invariant (Bắt buộc khi code liên quan AI)

```
1. AI CHỈ trình bày sự thật có trích dẫn nguồn
2. AI KHÔNG ra quyết định thay HTX
3. AI KHÔNG khuyến nghị hành động cụ thể
4. Mọi số liệu phải kèm nguồn citation
```

- FastAPI `/predict`: KHÔNG trả về treatment/recommendation — chỉ `disease_name` + `confidence_score`
- API response từ chatbot/bulletin **PHẢI** chứa `sources` array (không được bỏ trống)
- Ollama model name: luôn dùng `process.env.OLLAMA_MODEL`, KHÔNG hardcode

---

## 7. Security Checklist

Trước khi submit PR, hãy tự kiểm tra:

- [ ] Không commit bất kỳ thứ gì vào `.env` files (chỉ `.env.example`)
- [ ] Không expose internal service ports ra ngoài Docker
- [ ] Không gọi MinIO SDK từ client component — chỉ pre-signed URLs
- [ ] Auth check phải server-side (`getServerSession`) — không tin client role
- [ ] Input validation bằng Zod trước khi xử lý business logic
- [ ] Không hardcode credentials/API keys vào code

---

## 8. CI/CD Pipeline

PR của bạn sẽ được kiểm tra tự động bởi `.github/workflows/ci.yml` (workflow "CI Quality Gate"), một dòng cho mỗi job:

| Job | Chạy gì |
|-----|---------|
| **Lint & Type Check** | `prisma validate`, ESLint, `tsc --noEmit` |
| **Lint FastAPI** | `py_compile`, pytest của `disease-api`, test huấn luyện mô hình chè, kiểm checksum mô hình |
| **Lint n8n Workflows** | Kiểm định dạng JSON của `workflows/` |
| **Change Scope** | Quyết định job dựng stack nào phải chạy theo phần mã bị đổi |
| **Unit Tests** | Jest (`npm test -- --ci`) |
| **Database Integration Tests** | `scripts/db-integration.sh --ci` trên Postgres dùng một lần |
| **Wave 6 Layout Screens** | Playwright, spec bố cục Wave 6 |
| **Story 0.1 Browser Smoke** | Playwright, luồng Story 0.1 |
| **Production Build** | `npm run build` (Next.js) |
| **Validate Scripts & Structure** | Cấu trúc và tên tài liệu, `DEPENDENCIES.md`, liên kết tài liệu, độ thuần của domain, không có jar Gradle wrapper nào được theo dõi |
| **REUSE & Secret Scan** | `reuse lint`, `scripts/license-header-check.py`, gitleaks trên toàn bộ lịch sử |
| **Docker Compose Smoke Test** | Khởi động `postgres` và `keycloak`, chạy `scripts/smoke-test.sh` |
| **Platform Unit Tests** | Test của outbox (Go), scanner, dataops, agent, telegram, zalo, CLI, appkit và mini-app; `platform/tests`; kiểm manifest |
| **Platform Smoke Test** | `make platform-up`, `make web-up` và các smoke của nền tảng, agentic, outbox |
| **Browser Smoke (Core)** | Playwright trên stack đã dựng |
| **Browser Smoke (Store & Apps)** | Playwright cho Kho ứng dụng và mini-app |
| **Mini-app Smoke** | Cài và kiểm mini-app trên stack |
| **Builder Smoke** | Kiểm nhà máy mini-app (builder) |
| **sdk-quickstart** | Mẫu `dxos init` của SDK (Python, Node, Go) |
| **Sector Acceptance** | `platform/tests/smoke-sectors.sh` |

Job dựng stack có thể được bỏ qua khi PR không đổi mã (xem job Change Scope). Mọi job chạy phải **PASS** trước khi PR được review.

---

## 9. Liên hệ

- **Maintainer**: OpenCoop Developers
- **GitHub Issues**: [OpenCoop-DX-OS/issues](https://github.com/maiychrus25/OpenCoop-DX-OS/issues)

---

Cảm ơn bạn đã đóng góp cho OpenCoop DX-OS! Mỗi đóng góp, dù lớn hay nhỏ, đều giúp cải thiện nền nông nghiệp số Việt Nam.

**Dự án:** OpenCoop DX-OS — Hệ điều hành chuyển đổi số mã nguồn mở đa hợp tác xã  
**Giấy phép:** MIT License  
**Copyright (c) 2026 OpenTea Developers**

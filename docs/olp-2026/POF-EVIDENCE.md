<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

<!-- REUSE-IgnoreStart -->

# Bằng chứng Proof of Freedom (WP07)

Tài liệu này là bản kiểm toán, không phải bản quảng bá: nó đối chiếu từng điều kiện trừ điểm của phần PoF (50 điểm) trong thể lệ
OLP Phần mềm nguồn mở 2026 với bằng chứng thật trong kho này, để giám khảo hoặc chủ dự án tự kiểm lại. Điều kiện nào cây mã
chưa chứng minh rõ ràng được ghi `FAIL` hoặc `UNVERIFIED` kèm lý do. Không có kết quả, mã lượt chạy, checksum hay nguồn gốc nào trong
tài liệu này mà người viết chưa tận mắt thấy.

Nguồn của 21 điều kiện: bảng PoF trên trang thể lệ của ban tổ chức (https://www.vfossa.vn/tin-tuc/the-le-olp-phan-mem-nguon-mo-nam-2026-760.html,
đọc ngày 2026-12-06). Tiền đề trang đó nêu: sản phẩm phải là phần mềm nguồn mở theo giấy phép được OSI công nhận và mã nguồn phải truy
cập tự do trên Internet. Đánh số 1.1 đến 6.3 là của tài liệu này (trang chỉ đánh số sáu tiêu chí).

Commit được mô tả: <điền khi chốt>
Thẻ phát hành: <điền khi chốt>
Lượt chạy cổng (CI Quality Gate, Release Acceptance): <điền khi chốt>

Cây mã mà người viết đọc và chạy lệnh: nhánh ứng viên `integrate/pof-50-candidate` tại `6769a3408` (đã gồm bốn làn: giấy phép, danh mục phụ
thuộc và SBOM, n8n tuỳ chọn, tài liệu). Làn phát hành 2.0.0 (đổi số bản, tệp nén nguồn) chưa nằm trong cây này: mọi điều phụ thuộc vào đó
ghi "chờ".

## Cách đọc cột trạng thái

- `PASS`: người viết đã chạy lệnh nêu trong dòng và thấy đạt, hoặc sự việc nhìn thấy ngay trong cây mã / trên trang công khai.
- `FAIL`: đã kiểm và không đạt.
- `UNVERIFIED`: chưa kiểm được, hoặc phụ thuộc việc chưa xảy ra (thẻ `v2.0.0`, một lượt chạy cổng). Dòng ghi rõ "chờ" cái gì.
- Mọi lệnh bên dưới chạy từ thư mục gốc của một bản clone (hoặc worktree) ngày 2026-12-06, chỉ đọc. Kết quả được rút gọn nhưng không sửa.
- Mốc "trước" là commit `c2e5f1156` (`main` trước các làn làm cứng).

Lệnh chuẩn bị dùng chung (môi trường ảo ngoài kho, chỉ để chạy kiểm tra):
`python3 -m venv <thư-mục-tạm> && <thư-mục-tạm>/bin/pip install "reuse[charset-normalizer]" -r platform/cli/requirements-dev.txt`.

## 1. Bảng 21 điều kiện

Tóm tắt (chi tiết ở mục 2):

| # | Điều kiện (nguyên văn của ban tổ chức) | Điểm trừ | Trạng thái |
|---|-----------------------------------------|---------:|------------|
| 1.1 | Có hệ thống quản lý mã nguồn công khai, nhưng không có web viewer | -3 | PASS |
| 1.2 | Có hệ thống quản lý mã nguồn nhưng không được truy cập mở | -3 | PASS |
| 1.3 | Có hệ thống quản lý mã nguồn nhưng trên thực tế không được sử dụng | -5 | PASS |
| 2.1 | Giấy phép không được ghi trong từng tệp mã | -5 | PASS (có giới hạn, xem điều kiện 2.1) |
| 2.2 | Mã nguồn tự thân chứa sự không tương thích của các giấy phép | -5 | PASS (đánh giá bằng đọc, xem điều kiện 2.2) |
| 2.3 | Mã nguồn không có thông báo về mục đích của giấy phép | -5 | PASS |
| 2.4 | Mã nguồn không bao gồm một bản sao toàn văn giấy phép | -5 | PASS |
| 3.1 | Dự án không có phát hành | -5 | PASS |
| 3.2 | Dự án không thực hiện phát hành theo phiên bản | -3 | PASS |
| 3.3 | Sử dụng các định dạng không phải là mở cho bản phát hành (vd., zip, .rar, .arj, …) | -3 | PASS (có ngoại lệ GitHub zip, xem điều kiện 3.3) |
| 4.1 | Không có hướng dẫn dịch từ mã nguồn | -5 | PASS |
| 4.2 | Mã nguồn được cấu hình bằng cách sửa thủ công vào các tệp header | -5 | PASS |
| 4.3 | Mã nguồn không cấu hình được trước khi dịch | -5 | PASS |
| 4.4 | Mã nguồn được dịch bằng công cụ nguồn đóng hoặc tự tạo | -5 | PASS (phần lõi; ngoại lệ iOS và Windows, xem điều kiện 4.4) |
| 4.5 | Chương trình không thể hoạt động nếu nằm ngoài thư mục mã nguồn | -5 | UNVERIFIED |
| 5.1 | Không cố gắng sử dụng các thư viện sẵn có trong hệ thống | -5 | PASS |
| 5.2 | Phát hành cùng với gói đính kèm của các dự án khác mà nó phụ thuộc vào | -5 | PASS (có ngoại lệ, xem điều kiện 5.2) |
| 5.3 | Mã nguồn của gói đính kèm đã bị chỉnh sửa | -5 | PASS (có ngoại lệ, xem điều kiện 5.3) |
| 6.1 | Không có ghi nhận quản lý lỗi phần mềm (bug tracker) | -5 | PASS |
| 6.2 | Không có lịch sử thay đổi mã nguồn (changelog) | -5 | PASS |
| 6.3 | Không có tài liệu readme và hướng dẫn | -5 | PASS |

Đếm: 20 `PASS`, 0 `FAIL`, 1 `UNVERIFIED`. Chưa dòng nào phụ thuộc vào thẻ `v2.0.0` bị đếm thành `PASS` một mình: các phần chờ thẻ nằm ở mục 4 và mục 5.

## 2. Chi tiết từng điều kiện

### Tiêu chí 1. Sử dụng hệ thống quản lý mã nguồn trên Internet (5 điểm)

**1.1 PASS.** Trang web của kho là web viewer của GitHub.
- Bằng chứng: https://github.com/maiychrus25/OpenCoop-DX-OS.
- Lệnh (không đăng nhập): `curl -sI https://github.com/maiychrus25/OpenCoop-DX-OS | head -1`. Kết quả ngày 2026-12-06: `HTTP/2 200`.
  `curl -sI https://github.com/maiychrus25/OpenCoop-DX-OS/blob/main/LICENSE | head -1`: `HTTP/2 200`.
- Giới hạn: chỉ nhìn được từ bên ngoài, tại thời điểm chạy lệnh.

**1.2 PASS.** Kho công khai, không cần đăng nhập.
- Lệnh (không đăng nhập, Python chuẩn đọc `https://api.github.com/repos/maiychrus25/OpenCoop-DX-OS`): `private: False`, `visibility: public`,
  `default_branch: main`, `license: MIT (spdx_id MIT)`, `has_issues: True`, `pushed_at: 2026-12-06T10:53:13Z`.
- Giới hạn: kho từng được chuyển sang riêng tư theo thông tin của người điều phối (không có trong kho) và chủ dự án cần nó công khai trước
  2026-12-07. Kết quả trên đúng tại lúc chạy; phải chạy lại lệnh này đúng ngày chấm.

**1.3 PASS.** Hệ thống quản lý mã nguồn được dùng thật.
- Lệnh: `git log origin/main --oneline | wc -l` ra `4490`; GitHub Search API: `is:pr is:merged` = 250, `is:pr is:open` = 2.
- Giới hạn: số commit tính trên lịch sử `main` sau lần viết lại ngày 2026-12-06 (mục 4, "Lịch sử Git").

### Tiêu chí 2. Cấp phép PMMN theo giấy phép OSI-approved (10 điểm)

**2.1 PASS (có giới hạn).** Mỗi tệp mã tự khai báo giấy phép bằng `SPDX-License-Identifier`, hoặc tệp `.license` đi kèm, hoặc một dòng có lý do trong danh sách cho phép.
- Bằng chứng: `LICENSE:1` (MIT); `REUSE.toml:7-11` (chú thích phủ toàn kho, MIT); `scripts/license-header-check.py` (kiểm tra, chạy ở
  `.github/workflows/ci.yml:389` trong job "REUSE & Secret Scan", ngay sau `reuse lint` ở `ci.yml:386`); `scripts/license-header-allowlist.txt`;
  `platform/tests/test_license_header_check.py`; `docs/olp-2026/license-compliance.md` (phân loại theo thư mục).
- Lệnh và kết quả:
  - `python3 scripts/license-header-check.py` rút gọn: `tracked files: 5136` / `allowlisted:generated: 2` / `allowlisted:third-party: 24` / `inline: 4583` /
    `other-not-source: 493` / `sidecar: 17` / `sidecar-file: 17` / dòng cuối `OK`.
  - `reuse lint` (reuse 6.3.0, môi trường ảo tạm): `Bad licenses: 0`, `Missing licenses: 0`, `Used licenses: Apache-2.0, BSD-3-Clause, CC-BY-4.0, MIT, OFL-1.1`,
    `Files with copyright information: 5104 / 5104`, `Files with license information: 5104 / 5104`, dòng cuối `Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)`.
  - Mốc "trước": cùng kiểm tra chạy trên cây `c2e5f1156` (xuất ra thư mục tạm, dùng đúng `license-header-check.py` của ứng viên, danh sách cho phép rỗng):
    `tracked files: 5092`, `VIOLATION: 629`, `inline: 3980`, dòng cuối `FAIL`. Phần lớn là tệp chỉ có hai dòng văn xuôi
    "Copyright (c) 2026 OpenTea Developers / Licensed under the MIT License" (ví dụ `apps/web/src/app/layout.tsx:1-2`, `scripts/validate-env.sh:2-3`, `.github/workflows/ci.yml:1-2` tại `c2e5f1156`) hoặc không có dòng nào.
    Một giám khảo đọc văn xuôi đó là "có ghi giấy phép" vẫn có thể coi tiêu chí đã đạt từ trước; con số 629 là do kiểm tra nghiêm hơn của làn A, không phải kết luận của ban tổ chức.
- Giới hạn, nói thẳng (xem thêm mục 4, "2.1"):
  - Kiểm tra không chấp nhận chú thích `REUSE.toml` cho tệp nguồn, nhưng nhận danh sách cho phép (26 tệp: 24 loại `third-party` là tệp khuôn Flutter và Gradle wrapper; 2 loại `generated`: `apps/web/next-env.d.ts`, `apps/web/prisma/migrations/migration_lock.toml`).
  - 17 tệp `.license` (đếm bằng lệnh: `git ls-files '*.license'`): 11 migration Prisma đã áp dụng (không sửa byte vì Prisma tính checksum), `.github/workflows/ci.yml`, `docker/docker-compose.yml`, `docker/docker-compose.release.yml`, `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` (BSD-3-Clause), `miniapps/org-erp/go.sum`, `miniapps/org-hrm/go.sum`.
  - 493 tệp không thể mang chú thích (hoặc không tính là mã): ảnh (png 105, webp 34, jpg 32, gif 7), phông (woff2 14, ttf 4), mp4 12, JSON, markdown không có tiêu đề, `.gitkeep`, tệp khoá. Chúng chỉ được phủ bởi `REUSE.toml`. Đếm theo đuôi bằng một đoạn Python đọc `git ls-files`; tổng khác số của công cụ vài đơn vị vì cách xếp tệp `.license`.
  - Kiểm tra là kiểm có dòng khai báo, không kiểm nội dung dòng đó đúng chủ bản quyền; chủ bản quyền không đồng nhất (xem 2.2).
  - Kết quả CI (lượt `47637385287`, CI Quality Gate, commit `0e0c2a5e88e5ac803e9b2ebdc4fa231613e07a26`, conclusion `success`): các bước "REUSE compliance" và "Licence header check" đều `success`. Lượt này là trước khi gộp làn tài liệu; ứng viên `6769a3408` chưa có lượt CI riêng (xem mục 5).

**2.2 PASS (đánh giá bằng đọc; không có công cụ nào chứng minh "không tương thích").** Giấy phép của mã dự án là MIT; các giấy phép khác trong cây
(Apache-2.0, BSD-3-Clause, CC-BY-4.0, OFL-1.1) đều cho phép phân phối cùng mã MIT; thành phần copyleft chạy như dịch vụ riêng, không sao chép mã vào cây.
- Bằng chứng: `LICENSES/` (5 văn bản); `DEPENDENCIES.md:127` (PostGIS GPL-2.0-or-later), `:134` (ClamAV GPL-2.0), `:154` (psycopg LGPL-3.0, liên kết động, không sửa),
  `:218` (poppler-utils, chạy như chương trình riêng), `:132` (n8n Sustainable Use License, không OSI), `:415` (fsfe/reuse-action GPL-3.0-or-later, chỉ CI);
  `docs/olp-2026/license-compliance.md` mục 4 và 5; `docker/docker-compose.yml:268` (`profiles: ["workflow"]` của n8n); `docs/adr/0008-n8n-optional-component.md`.
- Lệnh: `git grep -I -l -e "GNU General Public License" -e "GNU Lesser General" -e "GPL-" -e "AGPL"` trả về 15 tệp, đều là tài liệu (`DEPENDENCIES.md`, `README.en.md`,
  `docs/...`), `docker/docker-compose.yml` (một dòng chú thích), `platform/builder/allowed-requirements.txt`, `platform/cli/dxos_cli/manifest.py` (danh sách mã giấy phép). Không có tệp văn bản giấy phép GPL, LGPL hay AGPL nào trong cây (`ls LICENSES` ra 5 tệp).
- n8n: dịch vụ nằm ở profile `workflow`, nên `make platform-up`, `make up-core` và `docker compose up` trần không khởi động nó (`CHANGELOG.md` mục `[Unreleased]`, ADR 0008). Lượt CI `47637385287` có bước "Core Without n8n" `success` (kiểm: không container nào dùng ảnh n8n, không có khoá API LLM ngoài).
- Giới hạn (xem mục 4 "2.2"): (1) đánh giá tương thích là đọc, không phải kết quả công cụ; (2) cài mini-app `tea-shop` hoặc `hello-node` khi n8n tắt vẫn kéo ảnh n8n để nhập workflow (ADR 0008, mục "Cái gì cần n8n"); (3) 50 ảnh chưa rõ nguồn (mục 4); (4) ba ứng dụng `apps/staff-desktop`, `apps/staff-mobile`, `apps/tea-iot` ghi chủ bản quyền "Vu Dinh Dat" (MIT, `apps/*/LICENSE:3`), khác `LICENSE:3` ("OpenTea Developers"), cùng giấy phép nên không mâu thuẫn; (5) tệp khuôn `flutter create` trong `apps/hub-mobile` được xếp BSD-3-Clause theo quyết định của người điều phối, chưa xác minh từ kho này rằng mã sinh ra từ khuôn thuộc BSD-3-Clause (`docs/olp-2026/license-compliance.md` mục 7).

**2.3 PASS.** Có thông báo giấy phép cho người đọc kho và trong từng tệp.
- Bằng chứng: `README.md:19` (huy hiệu), `README.md:241`, `README.md:307-309` (mục "Giấy phép và ghi nhận": MIT, danh mục `DEPENDENCIES.md`, n8n và LLM ngoài là tuỳ chọn không OSI); `README.en.md:115-119` (mục "Licensing Transparency"); `LICENSE:1-3`; tiêu đề SPDX trong tệp (mục 2.1).
- Lệnh: `grep -n "Giấy phép và ghi nhận" README.md` ra `307:## Giấy phép và ghi nhận`.

**2.4 PASS.** Bản sao toàn văn giấy phép nằm trong kho và trong gói triển khai.
- Bằng chứng: `LICENSE` (21 dòng, văn bản MIT đầy đủ, chứa câu `THE SOFTWARE IS PROVIDED "AS IS"` và kết thúc ở `SOFTWARE.`); `LICENSES/MIT.txt`, `Apache-2.0.txt`, `BSD-3-Clause.txt`, `CC-BY-4.0.txt`, `OFL-1.1.txt`; `scripts/package-release.sh` đưa `LICENSE` và `LICENSES` vào `BUNDLE_PATHS`.
- Lệnh: `reuse lint` (kết quả ở 2.1) báo `Missing licenses: 0`, `Unused licenses: 0`.
- Giới hạn: `LICENSES/BSD-3-Clause.txt` chỉ mới có ở làn A; ở mốc "trước" `LICENSES/` có 4 tệp (không có BSD-3-Clause), dù một số tệp khuôn mang giấy phép đó (xem `git ls-tree -r c2e5f1156 --name-only | grep '^LICENSES/'`).

### Tiêu chí 3. Có ít nhất một bản phát hành (5 điểm)

**3.1 PASS.** Có phát hành, bản đầu tạo trước hạn nộp.
- Lệnh (không đăng nhập, Python chuẩn đọc `.../releases?per_page=100`): 51 bản phát hành, trong đó `models-2026.11` là bản đánh dấu prerelease (chứa mô hình `.keras` và `.onnx`, không phải bản sản phẩm); bản cũ nhất `v1.2.0` ngày 2026-11-07, bản mới nhất `v1.46.0` ngày 2026-12-03T14:11:34Z.
  `gh api repos/maiychrus25/OpenCoop-DX-OS/releases/latest --jq .tag_name` ra `v1.46.0`.
- Chờ: bản dự thi `2.0.0` (thẻ `v2.0.0`) chưa tạo; việc có `v2.0.0` không đổi điều kiện này (đã có phát hành từ 2026-11-07), nhưng README, `docs/dev-setup.md` còn trỏ tới `1.46.0` cho tới khi làn phát hành được gộp (mục 5).

**3.2 PASS.** Phát hành theo phiên bản SemVer.
- Bằng chứng: `.github/workflows/release.yml` (chạy khi đẩy thẻ `v*.*.*`; bước `verify` gọi `scripts/release-notes.sh`, dòng 17 từ chối phiên bản không phải SemVer, đối chiếu `apps/web/package.json:3` và `CHANGELOG.md`); `CHANGELOG.md` dùng "Semantic Versioning" (dòng 6).
- Lệnh: `git tag -l 'v*' | sort -V | sed -n '1p;$p'` ra `v1.2.0` và `v1.46.0`; `git ls-remote --tags origin | wc -l` ra 107 dòng (gồm dòng thẻ gốc đã giải).

**3.3 PASS (có ngoại lệ).** Tệp phát hành do dự án tạo là `.tar.gz` và `SHA256SUMS`.
- Lệnh: `gh release view v1.46.0 --repo maiychrus25/OpenCoop-DX-OS --json assets --jq '.assets[].name'` ra `opentea-dx-os-1.46.0.tar.gz` và `SHA256SUMS`.
  Đếm trên cả 51 bản: đuôi `gz` 50, `SHA256SUMS` 51, `keras` 2, `onnx` 1 (hai mô hình và một giọng đọc nằm ở bản `models-2026.11`). Không bản nào có `.zip`, `.rar` hay `.arj` do dự án tải lên.
- Ngoại lệ: GitHub tự thêm liên kết "Source code (zip)" và "Source code (tar.gz)" vào mọi trang phát hành, không tắt được; dự án không kiểm soát được. Ban tổ chức có thể đếm liên kết zip đó.
- Chờ 2.0.0: `release.yml:126-132` đã có bước sinh `source.spdx.json` (SPDX JSON, `scripts/sbom.sh`), `release.yml:168-169` đính nó vào bản phát hành; chưa bản nào đã phát hành có tệp này (`CHANGELOG.md` mục `[Unreleased]`, `README.en.md:119` nói đúng như vậy). Tệp nén mã nguồn `opencoop-dx-os-<phiên bản>-source.tar.gz` thuộc làn phát hành, chưa nằm trong cây. Cả hai: `UNVERIFIED` cho tới khi có thẻ `v2.0.0` và lượt `release.yml` chạy xong.

### Tiêu chí 4. Cài đặt, dịch từ mã nguồn (10 điểm)

**4.1 PASS.** Có hướng dẫn dịch từ mã nguồn.
- Bằng chứng: `README.md:165-222` (mục "Bắt đầu nhanh": yêu cầu Git, Docker, Docker Compose 2.24+, Make; mục 2 "Biên dịch và chạy từ mã nguồn" là `bash download-model.sh`, `make platform-up`, `make web-up`); `docs/dev-setup.md:5-30` (yêu cầu hệ thống và các bước); `README.en.md` (mục Quick Start).
- Lệnh: `python3 scripts/check-doc-links.py` ra `check-doc-links: 0 broken link(s)` (liên kết nội bộ của các tài liệu này còn sống).
- Dựng từ mã nguồn trên máy sạch: người viết không chạy (cấm chạy `make` và Docker). Bằng chứng gián tiếp: lượt CI `47637385287` có job "Platform Smoke Test" (dùng `make platform-up`, bước "Seed Demo Data" dùng `make demo-base-seed`) và "Production Build" đều `success`, trên `0e0c2a5e` (chưa gồm làn tài liệu).
- Mốc "trước": `README.md` của `c2e5f1156` dùng `cd apps/web && npm run seed` ở Quick Start (cần Node trên máy); nay dùng `make demo-base-seed` trong container (`docs/dev-setup.md:21-26`).

**4.2 PASS.** Cấu hình không bằng cách sửa tệp header.
- Bằng chứng: cây không có tệp `*.h` hay `*.hpp` nào của dự án ngoài tệp cầu nối `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` do Flutter sinh (một dòng `#import`); không có `config.h`. Cấu hình bằng tệp môi trường sao từ mẫu: `.env.example`, `docker/.env.local.example` (`README.md:175-176`).
- Lệnh: `git ls-files '*.h' '*.hpp' '*.c' '*.cpp'` chỉ ra tệp cầu nối trên.

**4.3 PASS.** Cấu hình được trước khi dịch và chạy.
- Bằng chứng, tên biến người dựng đặt (chỉ ghi tên, không ghi giá trị): trong `docker/.env.local.example`: `DATABASE_URL`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `KEYCLOAK_DB_PASSWORD`, `AUTH_SECRET`, `KEYCLOAK_CLIENT_ID`, `KEYCLOAK_CLIENT_SECRET`, `AUTH_URL`, `KC_PUBLIC_ISSUER`, `KEYCLOAK_ADMIN`, `KEYCLOAK_ADMIN_PASSWORD`, `HASURA_GRAPHQL_ADMIN_SECRET`, `MINIO_ACCESS_KEY`, `MINIO_SECRET_KEY`, `DXOS_MQTT_DEVICES`, `DXOS_MQTT_INGEST_PASSWORD`, `OLLAMA_MODEL`, và các công tắc `DXOS_*` (mặc định tắt, ví dụ `DXOS_EXTERNAL_LLM`);
  trong `.env.example`: `OLLAMA_MODEL`, `DXOS_EXTERNAL_LLM`, `DATABASE_URL`, `AUTH_SECRET` và các công tắc `DXOS_*`;
  biến của Make và compose: `COMPOSE_PROJECT_NAME` (`Makefile:5`), `OPENTEA_VERSION` và `OPENTEA_IMAGE_PREFIX` (`docker/docker-compose.release.yml:19`), `DEMO_PASSWORD` (`Makefile:114`), `DXOS_BUILDER_TOOLS` (`platform/builder/Dockerfile:8`, mặc định `codex-cli`; công cụ `claude-code` độc quyền chỉ cài khi người dựng chọn, `DEPENDENCIES.md:348`).
- Lệnh: `grep -n -E "^[A-Z_]+=" .env.example docker/.env.local.example | wc -l` (đếm các biến của hai tệp mẫu).
- Giới hạn: người dựng phải tự điền các giá trị bí mật; mẫu để giá trị giả (`change_me...`) và compose từ chối khởi động với chúng (`release.yml:155-157`).

**4.4 PASS (phần lõi; có ngoại lệ).** Công cụ dựng lõi là công cụ nguồn mở có tên tuổi; không có công cụ dựng tự tạo trong đường dựng tài liệu hoá.
- Công cụ và giấy phép, đọc từ tệp LICENSE của upstream ngày 2026-12-06 (kết quả bằng một đoạn Python tải `raw.githubusercontent.com/<kho>/<nhánh>/LICENSE`):

  | Phần dựng | Công cụ | Giấy phép (dòng đầu tệp upstream) |
  |-----------|---------|-----------------------------------|
  | Mọi thứ trong container | Docker Engine (`moby/moby`) / Docker Compose (`docker/compose`) / BuildKit (`moby/buildkit`) | Apache License 2.0 (cả ba) |
  | `Makefile` | GNU Make | GPL-3.0 (`COPYING`, mirror `mirror/make`) |
  | `apps/web`, mini-app Node | Node.js, npm | Node.js: văn bản "Node.js is licensed for use as follows" (MIT, dòng đầu tệp `LICENSE`); npm: không kiểm lần này |
  | `platform/*`, `apps/disease-api`, `platform/cli` | Python (CPython), pip | CPython: tệp `LICENSE` mở đầu "A. HISTORY OF THE SOFTWARE" (PSF); pip: không kiểm lần này |
  | Mini-app Go (`miniapps/coop-*`, `shrimp-farm`, ...) | Go | BSD-3-Clause ("Copyright 2009 The Go Authors") |
  | `apps/staff-mobile` | Gradle | Apache License 2.0 |
  | `apps/hub-mobile` | Flutter SDK | BSD-3-Clause ("Copyright 2014 The Flutter Authors") |
  | `apps/staff-desktop`, `apps/tea-iot` | .NET SDK, WPF | MIT (`dotnet/sdk`, `dotnet/wpf`) |

- `./dxos` là CLI vận hành của chính dự án (`dxos`, MIT, mã trong `platform/cli`; tiêu đề SPDX ở `dxos:2-3`). Không bước nào của "Bắt đầu nhanh" mục 2 (`bash download-model.sh`, `make platform-up`, `make web-up`) cần nó trên máy chủ: `make platform-up` chạy `dxos-cli` trong container (`Makefile:21-23`, `gateway-sync`). Các mục tuỳ chọn sau đó (`make demo-up`, các `make demo-seed-*`, cài mini-app) có gọi `./dxos` trên máy chủ (`Makefile:109`, `:132`; `README.md:230`). Nó không phải trình biên dịch.
- Ngoại lệ: (a) bản dựng iOS của `apps/hub-mobile` cần Xcode, là phần mềm đóng của Apple; (b) `apps/staff-desktop/src/TeaStaff.Desktop` và `apps/tea-iot/src/TeaIot.App` nhắm `net10.0-windows` với WPF (`*.csproj`, `UseWPF`), chỉ dựng được trên Windows; (c) Docker Desktop (bản dành cho máy cá nhân) là sản phẩm có điều khoản riêng, nhưng Docker Engine và Compose là Apache-2.0 như bảng trên: người dựng trên Linux không cần Docker Desktop.
- Không có job CI nào dựng `apps/hub-mobile`, `apps/staff-mobile` hay `apps/tea-iot`: `grep -n -E "apps/(hub-mobile|staff-mobile|tea-iot)" .github/workflows/*.yml` chỉ ra `ci.yml:375` (kiểm checksum của `gradle-wrapper.jar`) và `ci.yml:526` (đó là `miniapps/hub-mobile`, một thư mục khác). Chỉ `apps/staff-desktop` có job dựng (`.github/workflows/staff-apps.yml:34`, `windows-latest`, `dotnet build` rồi `dotnet test`). Vì vậy việc dựng ba ứng dụng kia là `UNVERIFIED` trong CI.

**4.5 UNVERIFIED.** Chưa có bằng chứng chạy chương trình từ ngoài thư mục mã nguồn.
- Điều có trong cây: gói triển khai do `scripts/package-release.sh` tạo chỉ chứa cấu hình, dữ liệu, `platform/`, `apps/web/prisma` và tệp compose (`BUNDLE_PATHS`, không có mã ứng dụng); `platform/tests/test_core_without_n8n.py` kiểm bằng đọc rằng mọi thư mục máy chủ mà compose bản phát hành gắn vào đều nằm trong `BUNDLE_PATHS`, không nằm trong `apps/` hay `miniapps/` (lượt `pytest platform/tests` bên dưới đạt 431). `docker/docker-compose.release.yml` chạy bằng ảnh dựng sẵn (`image: ${OPENTEA_IMAGE_PREFIX:-ghcr.io/maiychrus25/opencoop-dx-os}-web:${OPENTEA_VERSION}`, dòng 19).
- Điều workflow Release Acceptance thật sự làm (đọc `.github/workflows/release-acceptance.yml`): chạy thủ công, trên nhánh `release/**` hoặc PR gắn nhãn `release-gate`; checkout kho, dựng ảnh từ mã nguồn ở commit kiểm hoặc kéo ảnh đã phát hành (chế độ pull), nạp ảnh, rồi dựng ngăn xếp bản phát hành bằng `docker-compose.release.yml` ngay trong thư mục đã checkout (job `acceptance`, bước `actions/checkout`) và chạy `platform/tests/release-acceptance.sh`. Pha `upgrade-rehearsal` kéo ảnh 1.45.0 đã phát hành, nâng cấp lên ứng viên, rồi lùi. Nó không giải nén `opentea-dx-os-<phiên bản>.tar.gz` ra một thư mục khác để chạy: `grep -n "package-release" .github/workflows/release-acceptance.yml` không ra dòng nào.
- Vì vậy: ảnh chạy được mà không cần mã nguồn là có thật (ảnh GHCR), nhưng chưa có lượt chạy nào chứng minh gói `.tar.gz` giải nén ở nơi khác tự khởi động được. Với 2.0.0 còn chờ: lượt Release Acceptance trên commit phát hành, và một lần thử giải nén gói ở thư mục ngoài kho.
- Lệnh một giám khảo có thể chạy sau khi có bản 2.0.0: tải tệp nén triển khai và `SHA256SUMS`, `sha256sum -c SHA256SUMS`, giải nén ở thư mục khác, làm theo khối C của mục "Triển khai hoặc nâng cấp từ gói phát hành" (`README.md:183-198`).
- Ghi chú về README: khối C dùng biến `COMPOSE="docker compose --env-file docker/.env.local -f docker/docker-compose.yml -f docker/docker-compose.release.yml"`: chạy được từ thư mục đã giải nén, nhưng khối này chưa được chạy trong lần kiểm này.

### Tiêu chí 5. Sử dụng thư viện và gói đính kèm (10 điểm)

**5.1 PASS.** Phụ thuộc lấy từ trình quản lý gói và ảnh upstream, có tệp khoá; kho không chép sẵn thư viện.
- Lệnh: `git ls-files | grep -ciE '\.min\.(js|css)$|/vendor/|/third_party/|/node_modules/'` ra `0`. Tệp khoá có trong cây: `apps/web/package-lock.json` (1), `apps/hub-mobile/pubspec.lock` (1), `go.sum` (9), `requirements*.txt` (35 tệp, 16 tệp `requirements.txt`).
- `DEPENDENCIES.md` liệt kê từng phụ thuộc trực tiếp kèm phiên bản và giấy phép; `scripts/check-dependencies-doc.py` (CI: `ci.yml:369`) kiểm mọi phụ thuộc trực tiếp của 52 tệp khai báo có trong catalogue.
  Lệnh: `python3 scripts/check-dependencies-doc.py` ra `OK: 0 direct dependencies missing from DEPENDENCIES.md (52 manifests read)`.
  Mốc "trước" (cùng kiểm tra trên cây `c2e5f1156`): `FAIL: 9 direct dependencies missing from DEPENDENCIES.md (52 manifests read)`: 7 gói `@types/*` (`apps/web/package.json`), `coverlet.collector` (`apps/staff-desktop/tests/...csproj`), `rsc.io/qr` (`miniapps/dragon-fruit/go.mod`, `miniapps/org-erp/go.mod`, `miniapps/shrimp-farm/go.mod`).
- Ảnh container cố định theo thẻ phiên bản (ví dụ `docker/docker-compose.yml:78` `quay.io/keycloak/keycloak:24.0.5`, `:373` `chrislusf/seaweedfs:4.50`, `:398` `clamav/clamav-debian:1.4.6`), không dùng `latest` (`grep -n latest docker/docker-compose.yml` không ra dòng nào).
- Giới hạn: ảnh nền cố định theo thẻ, không theo digest (`apps/web/Dockerfile:4` và `:16` dùng `node:20-alpine`, thẻ trôi theo bản vá); `apps/web/Dockerfile:10` dùng `npm install`, không phải `npm ci`, có chủ đích (CHANGELOG ghi lý do: SWC tuỳ chọn), `npm ci` ở đó chưa kiểm; `scripts/check-dependencies-doc.py` không đọc `apps/staff-mobile/gradle/libs.versions.toml`, Dockerfile, compose, gói apt: các phần đó do người giữ bằng tay (`DEPENDENCIES.md:9-13`).

**5.2 PASS (có ngoại lệ).** Không có thư viện của dự án khác được chép vào cây; phần đính kèm có khai báo.
- Bằng chứng: `THIRD_PARTY_NOTICES.md` (9 mục: phông, Gradle wrapper, tệp khuôn Flutter/Xcode/Android, ảnh/video/bản vẽ, tệp thử nghiệm, tệp khoá, mô hình AI không đính kèm, thứ cố ý không đính kèm, SBOM). `docs/olp-2026/license-compliance.md` mục 4.
- Những gì thật sự đính kèm: (a) phông Be Vietnam Pro (18 tệp, OFL-1.1, bốn thư mục; bản woff2 của `site/` lấy từ `@fontsource/be-vietnam-pro` 5.3.0, `THIRD_PARTY_NOTICES.md:16-20`); (b) `apps/staff-mobile/gradle/wrapper/gradle-wrapper.jar` (Apache-2.0); (c) tệp khuôn `flutter create` (37 tệp, BSD-3-Clause) và một tệp khuôn WPF (`AssemblyInfo.cs`); (d) `ai-models/class_names.txt` (MIT, nguồn ICTU-OpenAgri); (e) `piper-voices/vi_VN-vais1000-medium.onnx.json` (CC-BY-4.0); (f) ba tệp `weather.csv` (CC-BY-4.0, Open-Meteo); (g) 50 ảnh chưa rõ nguồn (dưới). Trọng số mô hình và giọng đọc không nằm trong git: `download-model.sh` tải và kiểm SHA-256 theo `models.sha256`.
- 50 ảnh chưa ghi nguồn (`THIRD_PARTY_NOTICES.md:67`): `apps/hub-mobile/assets/images/hero.jpg`, `hero2.jpg`, `dest.jpg` (3); `apps/web/public/images/auth-hills.jpg`, `tea-hills-*.jpg` (4); `apps/web/public/images/handbook/*.jpg` (4); `apps/web/public/images/officer/tour-*.jpg` (3); `apps/web/src/**/*.webp` (34) và `apps/web/src/components/features/bulletin/tea-shoot.jpg` (1); `docker/keycloak/themes/agrimarket/login/resources/img/keycloak-bg.png` (1).
  Lệnh đếm: `git ls-files` với các mẫu đường dẫn trên, `| wc -l` ra `50`. Kho không nói chúng từ đâu (không EXIF, không ghi chú commit, không tệp ghi công); chỉ người trong đội trả lời được. Không có gì trong cây nêu tác giả khác, nhưng đó không phải bằng chứng rằng chúng là của dự án. Đây là điểm mở: nếu một ảnh là của người khác thì là vấn đề giấy phép (mục 4).
- Số `210` ở `THIRD_PARTY_NOTICES.md:53` và `:69` (số tệp ảnh, phông, jar... đang theo dõi) đã cũ: lệnh trong chính tệp đó ra `225` ở ứng viên `6769a3408`, vì 15 tệp thêm sau khi viết (xem mục 4, "Lỗi tìm thấy ngoài tệp này").

**5.3 PASS (có ngoại lệ).** Gói đính kèm nguyên vẹn, trừ tệp khuôn mà dự án sửa tiếp và phông đổi định dạng.
- `gradle-wrapper.jar`: SHA-256 đo trực tiếp: `shasum -a 256 apps/staff-mobile/gradle/wrapper/gradle-wrapper.jar` ra `7d3a4ac4de1c32b59bc6a4eb8ecb8e612ccd0cf1ae1e99f66902da64df296172`. Giá trị Gradle công bố (`curl -sL https://services.gradle.org/distributions/gradle-8.14-wrapper.jar.sha256`): cùng giá trị. Tức là jar nguyên vẹn, là wrapper của Gradle 8.14. `apps/staff-mobile/gradle/wrapper/gradle-wrapper.properties:3` lại yêu cầu bản phân phối `gradle-9.9.0-bin.zip`, mà wrapper công bố của 9.9.0 là `621008afc4f5d59357fcf06ffa644dd5aade5e091bdc363742710445f73cdaf8` (cũng đọc trực tiếp): hai phiên bản khác nhau, chưa được thống nhất (`THIRD_PARTY_NOTICES.md` mục 2). CI giữ nó nguyên: `ci.yml:373-375`.
- Phông: các bản `woff2` ở `site/assets/fonts` và `apps/web/src/app/fonts` được chuyển từ TTF hoặc lấy từ gói `@fontsource` (`THIRD_PARTY_NOTICES.md:20`); OFL-1.1 cho phép nhưng người viết chưa so glyph từng tệp với upstream (UNVERIFIED).
- Tệp khuôn Flutter: 25 tệp trùng từng byte với khuôn tại commit `cc0734ac716fbb8b90f3f9db8020958b1553afa7` (ghi ở `apps/hub-mobile/.metadata`); 9 tệp khác khuôn vì dự án điền giá trị hoặc thêm dòng (`docs/olp-2026/license-compliance.md` mục 4). Đó là sửa của dự án trên tệp sinh ra từ khuôn, đã khai báo hai chủ bản quyền; không phải sửa một thư viện đính kèm.
- Không có bản sao sửa đổi của thư viện npm, Go hay Python trong cây (lệnh ở 5.1 ra 0).

### Tiêu chí 6. Tài liệu và giao tiếp (10 điểm)

**6.1 PASS.** GitHub Issues là bug tracker và đang được dùng.
- Lệnh (không đăng nhập, GitHub Search API): `repo:maiychrus25/OpenCoop-DX-OS is:issue is:open` = 21; `is:issue is:closed` = 46 (tổng 67 issue); issue đầu tiên `#1` tạo 2026-11-08T13:51:37Z, đã đóng.
  `has_issues: True` (mục 1.2).
- Bằng chứng trong cây: `.github/ISSUE_TEMPLATE/bug_report.yml` (mẫu báo lỗi song ngữ), `feature_request.yml`, `config.yml` (`blank_issues_enabled: false`, liên kết báo lỗ hổng bảo mật); `CONTRIBUTING.md:57-60` (mục "Báo lỗi và lỗ hổng"); `README.en.md:187`; `SECURITY.md:15-23` (báo lỗ hổng qua Private vulnerability reporting).
- Người viết không tạo issue nào.
- Giới hạn: số issue đếm lúc chạy lệnh; PR trong Search API không tính vào con số issue.

**6.2 PASS.** Có nhật ký thay đổi theo Keep a Changelog.
- Bằng chứng: `CHANGELOG.md:1-6` (định dạng Keep a Changelog 1.1.0, SemVer); `:8` `## [Unreleased]`; `:75` `## [1.46.0] - 2026-12-03`; cuối tệp `## [0.0.0] - 2026-07-09`; tổng 61 mục phiên bản.
  `scripts/release-notes.sh` buộc mỗi phát hành có mục tương ứng (`release.yml` bước "Check tag against package.json and CHANGELOG.md").
- Lệnh: `grep -c -E "^## \[" CHANGELOG.md` ra `61`.

**6.3 PASS.** Có README và hướng dẫn.
- Bằng chứng: `README.md` (tiếng Việt, mục "Bắt đầu nhanh" dòng 165), `README.en.md` (tiếng Anh), `docs/dev-setup.md` (cài đặt), `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `docs/README.md` (mục lục), `docs/adr/` (8 ADR), `docs/dev-setup.md`.
- Lệnh: `python3 scripts/check-doc-links.py` ra `check-doc-links: 0 broken link(s)` (CI: `ci.yml:371`). Mốc "trước": cùng kiểm tra trên `c2e5f1156` ra `CONTRIBUTING.md:20: ./docs/DESIGN.md` và `check-doc-links: 1 broken link(s)`.
- Chờ 2.0.0: các câu lệnh của hướng dẫn còn ghi `1.46.0` (`README.md:178` `make demo-up OPENTEA_VERSION=1.46.0`; `README.md:174` `git checkout v1.46.0`); phải đổi khi làn phát hành được gộp và thẻ `v2.0.0` có thật, nếu không hướng dẫn trỏ về bản cũ. `UNVERIFIED` cho tới lúc đó.
- Giới hạn: `docs/judging-guide.md` và kịch bản demo đã bị gỡ khỏi cây ứng viên khi gộp `main` (chủ dự án chủ ý bỏ tài liệu chấm khỏi trang giới thiệu); tài liệu này nằm trong `docs/olp-2026/` và không được README liên kết.

## 3. Bảng điểm trước và sau

Cột "Trước" ghi các điểm trừ mà một giám khảo có thể áp dụng ở `c2e5f1156`, kèm bằng chứng `đường-dẫn:dòng` ở mốc đó; đó là đọc của người viết, không phải điểm ban tổ chức đã chấm. Không tính con số đẹp: điều kiện mà việc áp dụng tuỳ cách đọc ghi rõ như vậy.

| Tiêu chí (tối đa) | Trước (`c2e5f1156`) | Sau (ứng viên `6769a3408`) |
|-------------------|---------------------|-----------------------------|
| 1. Kho mã nguồn (5) | Không đo được từ cây mã: kho từng ở chế độ riêng tư theo thông tin của người điều phối (không có trong kho), nay công khai. Điểm trừ 1.1-1.3 chỉ nhìn được từ bên ngoài | Công khai, `HTTP/2 200`, `private: False` (mục 2, 1.1-1.2). Phải kiểm lại ngày chấm |
| 2. Giấy phép OSI (10) | 2.1: 629 tệp nguồn không có dòng `SPDX-License-Identifier` theo kiểm tra của làn A (575 tệp chỉ có hai dòng văn xuôi, ví dụ `apps/web/src/app/layout.tsx:1-2`; phần còn lại không có gì, ví dụ `scripts/validate-env.sh`, `database/*.sql`); giám khảo đọc văn xuôi là đủ thì có thể không trừ. 2.2: n8n (không OSI) khởi động mặc định ở `docker/docker-compose.yml` (không có `profiles`). 2.3, 2.4 đạt (`LICENSE:1`, `README.md:307`); `LICENSES/` có 4 tệp, thiếu `BSD-3-Clause.txt` | 2.1: `license-header-check.py` `OK` (5136 tệp theo dõi); 17 `.license`, 26 tệp trong danh sách cho phép. 2.2: n8n ở profile `workflow` (`docker-compose.yml:268`), ADR 0008. `LICENSES/` có 5 tệp; `reuse lint` 5104/5104 |
| 3. Phát hành (5) | Đã có 50 bản phát hành `.tar.gz` + `SHA256SUMS` (`v1.2.0` đến `v1.46.0`) trước hạn nộp. Điểm trừ có thể: liên kết zip tự thêm của GitHub (3.3) | Như cũ; không dự án nào tắt được liên kết zip. Có thêm bước sinh SPDX JSON (`release.yml:129-132`, `:169`) và chờ tệp nén nguồn, cả hai chờ thẻ `v2.0.0` |
| 4. Dựng từ mã nguồn (10) | 4.1: có hướng dẫn nhưng Quick Start cần Node trên máy cho bước nạp dữ liệu (`cd apps/web && npm run seed`). 4.4/4.5: như nay | 4.1-4.3 đạt (mục 2). 4.4 đạt cho lõi; ngoại lệ iOS (Xcode) và WPF (Windows). 4.5 `UNVERIFIED` (chưa chạy gói giải nén ngoài kho) |
| 5. Thư viện và gói đính kèm (10) | Không có `THIRD_PARTY_NOTICES.md`; `DEPENDENCIES.md` thiếu 9 phụ thuộc trực tiếp theo `check-dependencies-doc.py` (`@types/*` x7, `coverlet.collector`, `rsc.io/qr`); Gradle wrapper jar không được đối chiếu checksum | `THIRD_PARTY_NOTICES.md` (9 mục); `check-dependencies-doc.py` `OK` (52 tệp khai báo); checksum của `gradle-wrapper.jar` đối chiếu trong `ci.yml:373-375` (jar là wrapper 8.14, properties yêu cầu 9.9.0). 50 ảnh chưa rõ nguồn |
| 6. Tài liệu (10) | Một liên kết hỏng `CONTRIBUTING.md:20` (`./docs/DESIGN.md`); thương hiệu cũ trong nhiều tệp; `SECURITY.md` nêu TOTP bắt buộc không đúng với 1.46.0 (làn D) | `check-doc-links.py` 0 liên kết hỏng; README, README.en, dev-setup, CONTRIBUTING, SECURITY cập nhật; vẫn còn tên "OpenTea DX-OS" ở các tài liệu lịch sử (danh sách trong báo cáo làn D) |

Tổng: người viết **chứng minh được bằng bằng chứng đã chạy hoặc nhìn thấy** các điều kiện 1.1-1.3, 2.1-2.4, 3.1-3.3, 4.1-4.4, 5.1-5.3, 6.1-6.3 ở mốc `6769a3408` (20 trên 21 điều kiện), tức 20 điều kiện không bị trừ nếu giám khảo đọc như tài liệu này. Điều còn **chờ**: 4.5 (chạy gói triển khai ngoài kho, chờ lượt Release Acceptance và một lần giải nén); tệp SPDX JSON và tệp nén nguồn của 2.0.0 (chờ thẻ `v2.0.0`); hướng dẫn trỏ về `1.46.0` (chờ làn phát hành); lượt CI đầy đủ trên commit chốt (chờ cổng). Không có phép cộng điểm ở đây: ban tổ chức không công bố trọng số từng dòng ngoài mức "điểm trừ" nêu ở mục 1.

## 4. Rủi ro và ngoại lệ chưa giải quyết

**1.x, cần kiểm từ bên ngoài.** Việc kho công khai và có web viewer chỉ thấy được khi không đăng nhập. Lệnh: `curl -sI https://github.com/maiychrus25/OpenCoop-DX-OS | head -1` và đọc `https://api.github.com/repos/maiychrus25/OpenCoop-DX-OS` trường `private`. Kết quả quan sát 2026-12-06: `HTTP/2 200`, `private: False`. Phải chạy lại ngày 2026-12-07.

**2.1, kiểm tra chứng minh gì và không chứng minh gì.** `license-header-check.py` chứng minh mỗi tệp có đuôi nguồn có một dòng khai báo giấy phép (trong tệp, ở `.license`, hoặc trong danh sách cho phép). Nó không chứng minh dòng đó đúng. Danh sách cho phép (`scripts/license-header-allowlist.txt`) gồm hai lớp: `third-party` (24 tệp khuôn Flutter và Gradle wrapper, chủ bản quyền thật là upstream) và `generated` (2 tệp do công cụ ghi). Có 17 tệp `.license` (liệt kê ở mục 2, 2.1). Các tệp không mang chú thích được (ảnh, phông, JSON, markdown, tệp khoá, `.gitkeep`) chỉ nằm dưới `REUSE.toml`; `reuse lint` coi như đạt. Tệp `.license` cho migration Prisma ghi chủ bản quyền theo tệp gốc; chưa kiểm hành vi Prisma khi thư mục migration có thêm tệp lạ (`prisma migrate deploy` cần PostgreSQL).

**2.2, ảnh, copyleft, n8n.**
- 50 ảnh chưa rõ nguồn (danh sách ở 5.2). Lịch sử commit chỉ cho biết ai thêm tệp, không cho biết ảnh từ đâu; chỉ người trong đội trả lời được.
- Thành phần copyleft chạy như dịch vụ hoặc chương trình riêng: PostGIS, ClamAV, poppler-utils, psycopg (LGPL, liên kết động, không sửa), git (chỉ trong ảnh `dxos-builder` tuỳ chọn), fsfe/reuse-action (CI). Giải thích ở `docs/olp-2026/license-compliance.md` mục 5. Mosquitto là EPL-2.0 (`DEPENDENCIES.md`), không phải GPL. Cách dùng đó không buộc mã của dự án phải theo giấy phép của chúng; đây là đọc của người viết, không phải ý kiến pháp lý.
- n8n (Sustainable Use License, không OSI) tuỳ chọn và tắt mặc định (`docker/docker-compose.yml:266-268`, ADR 0008). `@anthropic-ai/claude-code` (độc quyền) chỉ vào ảnh `dxos-builder` khi người dựng đặt `DXOS_BUILDER_TOOLS` (`platform/builder/Dockerfile:15`, `DEPENDENCIES.md:348`); mặc định là `codex-cli`. Các dịch vụ LLM bên ngoài (Groq, OpenAI, Anthropic) tắt khi `DXOS_EXTERNAL_LLM` rỗng (`.env.example`).
- Mattermost Team Edition (`mattermost/mattermost-team-edition:12.1.0`) nằm ở `docker/docker-compose.yml:886`, `DEPENDENCIES.md:147` ghi MIT; người viết không đọc lại giấy phép upstream (UNVERIFIED).

**3.3, định dạng phát hành.** Tệp do dự án đính kèm: `.tar.gz`, `SHA256SUMS` (và `source.spdx.json` từ bản sau). GitHub luôn thêm liên kết "Source code (zip)" và "Source code (tar.gz)"; không tắt được. Các bản đến `v1.46.0` (cả 50 bản sản phẩm) chỉ có `opentea-dx-os-<phiên bản>.tar.gz` và `SHA256SUMS`; lệnh:
`gh release view v1.46.0 --repo maiychrus25/OpenCoop-DX-OS --json assets --jq '.assets[].name'`.

**4.2 và 4.3, cấu hình.** Cấu hình bằng hai tệp môi trường sao từ mẫu (`.env.example`, `docker/.env.local.example`) và biến của Make (`OPENTEA_VERSION`, `OPENTEA_IMAGE_PREFIX`, `COMPOSE_PROJECT_NAME`, `DEMO_PASSWORD`, `DXOS_BUILDER_TOOLS`), không sửa tiêu đề mã. Người dựng đặt các biến bí mật ở 4.3 trước khi chạy; mẫu để giá trị giả và compose từ chối khởi động với chúng.

**4.4, công cụ dựng.** Bảng ở 4.4. Phần cần phần mềm đóng: iOS cần Xcode (không có CI dựng `apps/hub-mobile`), WPF cần Windows (`apps/staff-desktop` có job `windows-latest`; `apps/tea-iot` không có job). `apps/staff-mobile` (Gradle) không có job dựng. Chưa dựng được ba ứng dụng này không ảnh hưởng đường "Bắt đầu nhanh" (lõi, web, plugin), nhưng một giám khảo thử dựng chúng sẽ cần nền tảng nói trên.

**4.5, chạy ngoài thư mục mã nguồn.** Release Acceptance chạy trong bản checkout, không giải nén gói; xem 4.5. `UNVERIFIED` cho 2.0.0 tới khi workflow đó chạy trên commit phát hành, kèm một lần giải nén gói ở thư mục khác. Khối C của README nói `./dxos` không có trong gói (không có `Makefile` trong gói: `scripts/package-release.sh` không đưa `Makefile` vào `BUNDLE_PATHS`).

**5.1, 5.2, 5.3, gói đính kèm.** Liệt kê ở 5.2. Gradle wrapper: jar 8.14 nguyên vẹn nhưng properties nói 9.9.0; chưa có quyết định thay jar (`THIRD_PARTY_NOTICES.md` mục 2). Ảnh khuôn Flutter (biểu tượng ứng dụng) vẫn là logo Flutter (`THIRD_PARTY_NOTICES.md:47`, mục mở). Phụ thuộc Docker: ảnh cố định theo thẻ, không theo digest. `npm install` còn ở `apps/web/Dockerfile:10` và ở `.github/workflows/release-acceptance.yml:264` (làn C không đổi hai chỗ này, có lý do ghi trong `CHANGELOG.md`).

**6.1.** GitHub Issues là bug tracker. Lệnh đếm (không đăng nhập, `search/issues`): xem 6.1 (21 mở, 46 đóng). Người viết không tạo issue.

**6.2 và 6.3.** `CHANGELOG.md`: mục đầu `[0.0.0] - 2026-07-09`, mục mới nhất đã phát hành `[1.46.0] - 2026-12-03`, mục `[Unreleased]` ở `CHANGELOG.md:8` chứa các thay đổi của bốn làn làm cứng (chờ chuyển thành `[2.0.0]` khi phát hành). Danh sách tài liệu ở 6.3. Còn tên "OpenTea DX-OS" ở các tài liệu lịch sử (`docs/project-context.md`, `business-analysis.md`, `product-roadmap.md`, `database-schema.md`, `api-contract.md`, `rules-and-limits.md`, `testing-strategy.md`, `DESIGN.md`, ADR 0003/0004 theo báo cáo làn D) và nhiều định danh chạy còn tên cũ (`opentea-*` container, `agrimarket` realm, `OPENTEA_VERSION`, tệp nén `opentea-dx-os-<phiên bản>.tar.gz`): đây là tên kỹ thuật cũ, không phải lỗi giấy phép, nhưng giám khảo sẽ thấy hai tên.

**Lịch sử Git (sự việc giám khảo có thể hỏi).** Ngày 2026-12-06, lịch sử của `main` bị viết lại để gỡ dòng đồng tác giả của một công cụ AI khỏi thông điệp của năm commit và 481 commit đứng sau chúng. Nội dung tệp, tác giả, người commit, ngày không đổi; chỉ mã cha đổi, nên mọi mã commit sau 2026-12-04 13:05 trong các tài liệu cũ là mã của lịch sử cũ. Một kịch bản độc lập so hai lịch sử: 4481 commit ở cả hai, đúng năm commit khác và mỗi commit khác đúng một dòng, cây mã ở đầu nhánh bằng nhau. Bốn chữ ký của các commit gộp do GitHub tạo mất theo. `main` được thay lúc 15:36, `integrate/wave6` lúc khoảng 15:45 (chủ dự án thay). Nguồn: ruling 113 trong `docs/masterplan/wave6/TechLead-rulings-2026-12-04.md:158`. Thẻ `v1.46.0` (commit `87f5e9eeadd32ece8a2551481846a29e71cb85e9`, ngày 2026-12-03) nằm trước mốc đó nên không đổi.
Trạng thái lúc kiểm (2026-12-06, `origin/main` = `2e5b012ee`): `git log origin/main -i --grep='co-authored-by: claude' --format=%h | wc -l` ra `0`; `--grep='generated with'` ra `0`. Còn 6 commit trên `main` có dòng `Co-authored-by` của người khác, không phải AI trong đội: 4 dòng `CommandCodeBot` và 2 dòng `Copilot Autofix powered by AI` (lệnh: `git log origin/main -i -E --grep='co-authored-by' --format=%b | grep -i 'co-authored-by' | sed 's/<.*//' | sort | uniq -c`). Chủ dự án đã quyết định gỡ chúng; việc đó chưa được thực hiện tại lúc kiểm. Nếu lịch sử sẽ bị viết lại lần nữa trước ngày chấm, mọi mã commit trong tài liệu này (kể cả `Commit được mô tả`) phải lấy lại từ lịch sử mới.

**Lỗi tìm thấy ngoài tệp này (không sửa, chuyển điều phối).**
1. `docs/olp-2026/license-compliance.md` (các dòng 113-118, 120, 121, 132-134): các số dòng của `DEPENDENCIES.md` trích dẫn (108, 115, 196, 118, 124, 317, 375) đã trôi sau làn B (PostGIS nay ở `DEPENDENCIES.md:127`, ClamAV `:134`, poppler `:218`, git `:350`, reuse-action `:415`, Mosquitto `:140`); `docker/docker-compose.yml:395` (ClamAV) nay là `:398`; dòng chú thích MinIO nay ở `:369`, không phải `:366`.
2. `docker/docker-compose.yml:369`: chú thích "MinIO is an S3-compatible object storage (AGPL-3.0, OSI-approved)" nằm ngay trên dịch vụ SeaweedFS (`:373`, Apache-2.0); MinIO không còn trong compose. Chú thích sai.
3. `THIRD_PARTY_NOTICES.md:53` ghi 210 tệp; lệnh trong chính đoạn đó ra 225. 15 tệp thêm sau khi viết (`docs/assets/readme-banner.{png,svg}`, `docs/assets/social-preview.{png,svg}`, `docs/images/banner.png`, `docs/images/banner-en.png`, bảy tệp `docs/images/diagrams/*.gif`, `docs/screenshots/web/ai-command-center.png`, `docs/screenshots/web/platform-multi-htx.png`) và không nằm trong bảng nhóm ở mục 4 của tệp đó. Nguồn gốc các tệp này người viết không kiểm.
4. `DEPENDENCIES.md:1` ("Dependencies — OPEN DX-AGRIMARKET") và `:322` ("DX-AgriMarket does NOT import, link, or bundle n8n source code") còn tên thương hiệu cũ.
5. `ai-models/ATTRIBUTION.md:94` nói trọng số tải bằng `download-model.ps1`; còn `download-model.sh` (cùng cơ chế) không được nhắc.
6. `README.md:193`: `$COMPOSE stop web n8n` không kèm `--profile workflow`, và `README.md` (tiếng Việt) không còn liên kết `THIRD_PARTY_NOTICES.md`, không nói SBOM, không nói n8n tắt mặc định ở phần Bắt đầu nhanh: các sửa của làn C và làn D cho tệp này mất khi `6769a3408` gộp README biên tập của `main`. `README.en.md:119` và `:127-128` còn giữ đúng nội dung. (Compose tự bật profile của dịch vụ được gọi đích danh trong `stop`: người viết chưa kiểm hành vi này.)
7. `README.md:174` và `README.md:178` trỏ tới `v1.46.0` / `OPENTEA_VERSION=1.46.0` (chờ làn phát hành; không phải lỗi hôm nay).

## 5. Việc còn chờ trước khi đề xuất 50/50

| Dòng `UNVERIFIED` hoặc chờ | Chờ gì | Cách đóng |
|---------------------------|--------|-----------|
| 4.5 chạy ngoài thư mục mã nguồn | Lượt Release Acceptance trên commit phát hành; một lần giải nén gói triển khai ở thư mục ngoài kho | `gh workflow run release-acceptance.yml --ref <commit-chốt>` rồi `gh run view <id> --repo maiychrus25/OpenCoop-DX-OS --json conclusion,headSha`; giải nén `opentea-dx-os-2.0.0.tar.gz` sau khi kiểm `sha256sum -c SHA256SUMS`, làm theo khối C của README |
| 3.1 / 3.2 / 3.3 phần 2.0.0 | Thẻ `v2.0.0` và lượt `release.yml` chạy xong; kiểm tệp đính kèm | `gh release view v2.0.0 --repo maiychrus25/OpenCoop-DX-OS --json assets --jq '.assets[].name'` phải có tệp nén triển khai, tệp nén nguồn, `SHA256SUMS`, `source.spdx.json` |
| 6.3 / 4.1 hướng dẫn trỏ `1.46.0` | Làn phát hành 2.0.0 gộp vào ứng viên | `git grep -n "1\.46\.0" README.md README.en.md docs/dev-setup.md` không còn dòng nào mà ý muốn là bản dự thi |
| CI trên commit chốt | Lượt CI Quality Gate trên đúng commit sẽ gắn thẻ (lượt gần nhất người viết đọc được: `47637385287` trên `0e0c2a5e`, chưa gồm làn tài liệu, làn phát hành và lần gộp `main` cuối) | `gh run view <id> --repo maiychrus25/OpenCoop-DX-OS --json conclusion,headSha`; điền vào đầu tài liệu |
| 1.x vào ngày chấm | Kho còn công khai ngày 2026-12-07 | chạy lại lệnh ở mục 4, "1.x" |
| Điểm mở không thuộc 21 điều kiện nhưng có thể bị hỏi | Nguồn của 50 ảnh; chủ bản quyền "Vu Dinh Dat" ở ba ứng dụng; Gradle wrapper 8.14 so với 9.9.0; 6 commit có dòng `Co-authored-by` của người khác | Chủ dự án hoặc người trong đội trả lời; ghi vào `THIRD_PARTY_NOTICES.md` |

Chỉ đề xuất chủ dự án phê duyệt 50/50 khi mọi dòng trên đã có bằng chứng thật và `Commit được mô tả` ở đầu tài liệu đã điền.

<!-- REUSE-IgnoreEnd -->

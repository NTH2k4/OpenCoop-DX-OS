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

Commit được mô tả: `0a0cef4d239beb02eb229abd7f77bed1fa494edd` (`git rev-parse origin/main` và `git rev-parse 'v2.0.0^{commit}'` cùng ra mã này ngày 2026-12-06).
Thẻ phát hành: `v2.0.0` (thẻ có chú thích, `git cat-file -t v2.0.0` ra `tag`); bản phát hành công bố 2026-12-06T15:56:19Z, không phải bản nháp, không phải prerelease.
Lượt chạy cổng trên đúng commit đó (đọc bằng `gh run view <id> --repo maiychrus25/OpenCoop-DX-OS --json conclusion,headSha,name`; cả hai `headSha` là `0a0cef4d2…`):
CI Quality Gate `47660788844` (cổng chạy trên nhánh ứng viên tại đúng commit này, trước khi `main` được chuyển tới; `success`, 23 job) và Release Acceptance `47660792272` (`success`: "Boot release stack and probe", "Upgrade 1.45.0 to the candidate and roll back" và mười job dựng ảnh đều `success`; job chạy từ gói tải về bị bỏ qua ở chế độ dựng). Sau khi `main` được chuyển tới commit này:
CI Quality Gate `47665095581` (lượt chạy trên `main` tại cùng commit; `success`), Docker Publish `47669620933` (`success`); workflow Release trên thẻ `v2.0.0` `47665140201` (`success`, 35 job).
Điều kiện 4.5: Release Acceptance `47670797469` (`pull_version=2.0.0`, bắt đầu trên `main`; kết quả ở mục 2, 4.5).

Tài liệu này mô tả commit được phát hành `0a0cef4d2…` và thẻ `v2.0.0`. Một tài liệu không thể ghi mã của chính commit chứa nó, nên bản này được hoàn tất sau phát hành, trong một commit tài liệu về sau trên `main`. Bản nằm trong thẻ `v2.0.0` (`git show v2.0.0:docs/olp-2026/POF-EVIDENCE.md`) vẫn còn ba dòng đầu ghi `<điền khi chốt>` và các dòng "chờ thẻ"; bản trên `main` là bản đã đóng. Thẻ không bị di chuyển hay tạo lại khi tài liệu được hoàn tất: `git for-each-ref refs/tags/v2.0.0` ra đối tượng thẻ `e42d5c726755623f1531f256762d47d44cf0e9f9`, ngày thẻ `2026-12-06T22:08:56+07:00` (= 15:08:56Z), trỏ tới `0a0cef4d2…`; workflow Release trên thẻ bắt đầu 15:09:10Z và bản phát hành công bố 15:56:19Z; người viết không đẩy hay sửa thẻ nào. Việc thẻ chưa từng bị di chuyển trước lần kiểm này không đọc được từ máy người viết ngoài các mốc giờ trên.

Cây mã mà người viết đọc và chạy lệnh: `origin/main` = `0a0cef4d2…` (`apps/web/package.json:3` ghi `2.0.0`, `CHANGELOG.md:10` có mục `[2.0.0] - 2026-12-06`, `scripts/package-release.sh` tạo hai tệp nén, `docs/upgrading.md`). Các lệnh dưới đây chạy ngày 2026-12-06 trên cây đó, trừ khi dòng ghi khác; các số đếm cũ của cây ứng viên (5138 tệp, 5106 tệp REUSE, 4490 commit) đã được đo lại và thay.

## Cách đọc cột trạng thái

- `PASS`: người viết đã chạy lệnh nêu trong dòng và thấy đạt, hoặc sự việc nhìn thấy ngay trong cây mã / trên trang công khai.
- `FAIL`: đã kiểm và không đạt.
- `UNVERIFIED`: chưa kiểm được, hoặc phụ thuộc việc chưa xảy ra. Dòng ghi rõ lý do và chờ gì. Trong bản đã đóng này không dòng nào của 21 điều kiện mang trạng thái đó; một số dòng `PASS` mang giới hạn ngay trong ô trạng thái.
- Mọi lệnh bên dưới chạy từ thư mục gốc của một bản clone (hoặc worktree) ngày 2026-12-06, chỉ đọc. Kết quả được rút gọn nhưng không sửa.
- Mốc "trước" là commit `c2e5f1156` (`main` trước các làn làm cứng).

Lệnh chuẩn bị dùng chung (môi trường ảo ngoài kho, chỉ để chạy kiểm tra):
`python3 -m venv <thư-mục-tạm> && <thư-mục-tạm>/bin/pip install "reuse[charset-normalizer]" -r platform/cli/requirements-dev.txt`.

## 1. Bảng 21 điều kiện

Tóm tắt (chi tiết ở mục 2):

| # | Điều kiện (nguyên văn của ban tổ chức) | Điểm trừ | Trạng thái |
|---|-----------------------------------------|---------:|------------|
| 1.1 | Có hệ thống quản lý mã nguồn công khai, nhưng không có web viewer | -3 | PASS (đo ngày 2026-12-06; lặp lại ngày chấm 2026-12-07) |
| 1.2 | Có hệ thống quản lý mã nguồn nhưng không được truy cập mở | -3 | PASS (đo ngày 2026-12-06; lặp lại ngày chấm 2026-12-07) |
| 1.3 | Có hệ thống quản lý mã nguồn nhưng trên thực tế không được sử dụng | -5 | PASS |
| 2.1 | Giấy phép không được ghi trong từng tệp mã | -5 | PASS (có giới hạn: với ảnh, phông, dữ liệu, nhãn MIT của `REUSE.toml` chỉ là nhãn mặc định, không phải bằng chứng; xem 2.1) |
| 2.2 | Mã nguồn tự thân chứa sự không tương thích của các giấy phép | -5 | PASS (mã: MIT cùng Apache-2.0, BSD-3-Clause, CC-BY-4.0, OFL-1.1, không GPL/AGPL trong cây; đánh giá bằng đọc. 50 ảnh và ảnh minh hoạ của dự án: chủ bản quyền xác nhận sở hữu ngày 2026-12-06, `REUSE.toml` khai MIT. Giới hạn: biểu tượng logo Flutter là nhãn của bên thứ ba; dữ liệu tham chiếu biên soạn từ nguồn công khai; xem 2.2) |
| 2.3 | Mã nguồn không có thông báo về mục đích của giấy phép | -5 | PASS |
| 2.4 | Mã nguồn không bao gồm một bản sao toàn văn giấy phép | -5 | PASS |
| 3.1 | Dự án không có phát hành | -5 | PASS (52 bản phát hành, từ `v1.2.0`; bản dự thi `v2.0.0` công bố 2026-12-06T15:56:19Z) |
| 3.2 | Dự án không thực hiện phát hành theo phiên bản | -3 | PASS (thẻ `v2.0.0`; 55 thẻ, 54 thẻ `v*`) |
| 3.3 | Sử dụng các định dạng không phải là mở cho bản phát hành (vd., zip, .rar, .arj, …) | -3 | PASS (ngoại lệ: liên kết zip tự thêm của GitHub; tệp `.keras` của bản mô hình `models-2026.11` là vùng chứa zip; bốn tệp của `v2.0.0` là `.tar.gz`, văn bản `SHA256SUMS` và SPDX JSON) |
| 4.1 | Không có hướng dẫn dịch từ mã nguồn | -5 | PASS (thẻ `v2.0.0` có thật nên `git checkout v2.0.0` của README trỏ tới một thẻ tồn tại; giới hạn: người viết chưa dựng từ mã nguồn trên máy sạch, và đường "máy chủ không có Node" chưa có lượt chạy xác nhận, xem 4.1) |
| 4.2 | Mã nguồn được cấu hình bằng cách sửa thủ công vào các tệp header | -5 | PASS |
| 4.3 | Mã nguồn không cấu hình được trước khi dịch | -5 | PASS |
| 4.4 | Mã nguồn được dịch bằng công cụ nguồn đóng hoặc tự tạo | -5 | PASS (phần lõi; ngoại lệ: Xcode/iOS, Windows/WPF, Android SDK; giới hạn: không có job CI nào dựng `apps/hub-mobile`, `apps/staff-mobile`, `apps/tea-iot`; xem 4.4) |
| 4.5 | Chương trình không thể hoạt động nếu nằm ngoài thư mục mã nguồn | -5 | PASS (Core và web chạy từ gói triển khai tải về, giải nén ngoài mọi bản checkout: Release Acceptance `47670797469`, job "Run the published release from its downloaded bundle (no checkout)" `success`, `Release Acceptance: all probes passed`, 54 dòng `PASS`. Giới hạn: `./dxos` và dịch vụ `dxos-cli` cần bản checkout, nên không cài được mini-app từ gói giải nén) |
| 5.1 | Không cố gắng sử dụng các thư viện sẵn có trong hệ thống | -5 | PASS (giới hạn: Python chỉ ghim trực tiếp, NuGet/Gradle không có tệp khoá, psycopg[binary] mang libpq/OpenSSL riêng) |
| 5.2 | Phát hành cùng với gói đính kèm của các dự án khác mà nó phụ thuộc vào | -5 | PASS (có ngoại lệ: phông, dữ liệu tham chiếu, jar của Gradle; xem 5.2) |
| 5.3 | Mã nguồn của gói đính kèm đã bị chỉnh sửa | -5 | PASS (ngoại lệ: tệp khuôn Flutter dự án sửa tiếp; phông đổi định dạng chưa so glyph; xem 5.3) |
| 6.1 | Không có ghi nhận quản lý lỗi phần mềm (bug tracker) | -5 | PASS |
| 6.2 | Không có lịch sử thay đổi mã nguồn (changelog) | -5 | PASS |
| 6.3 | Không có tài liệu readme và hướng dẫn | -5 | PASS |

Đếm: 21 `PASS`, 0 `FAIL`, 0 `UNVERIFIED`. Các dòng `PASS` mang giới hạn trong ô trạng thái: 1.1 và 1.2 (đo ngày 2026-12-06, lặp lại ngày chấm), 2.1, 2.2, 3.3, 4.1, 4.4, 4.5, 5.1, 5.2, 5.3. Việc còn lại ở mục 5.

## 2. Chi tiết từng điều kiện

### Tiêu chí 1. Sử dụng hệ thống quản lý mã nguồn trên Internet (5 điểm)

**1.1 PASS.** Trang web của kho là web viewer của GitHub.
- Bằng chứng: https://github.com/maiychrus25/OpenCoop-DX-OS.
- Lệnh (không đăng nhập): `curl -sI https://github.com/maiychrus25/OpenCoop-DX-OS | head -1`. Kết quả ngày 2026-12-06 (16:07 UTC): `HTTP/2 200`.
  `curl -sI https://github.com/maiychrus25/OpenCoop-DX-OS/blob/main/LICENSE | head -1`: `HTTP/2 200`.
- Giới hạn: chỉ nhìn được từ bên ngoài, tại thời điểm chạy lệnh.

**1.2 PASS.** Kho công khai, không cần đăng nhập.
- Lệnh (không đăng nhập, Python chuẩn đọc `https://api.github.com/repos/maiychrus25/OpenCoop-DX-OS`): `private: False`, `visibility: public`,
  `default_branch: main`, `license: MIT (spdx_id MIT)`, `has_issues: True`; đo lại bằng `gh api repos/maiychrus25/OpenCoop-DX-OS` ngày 2026-12-06 (16:07 UTC): `private: false`, `visibility: public`, `default_branch: main`, `license: MIT`, `has_issues: true`, `pushed_at: 2026-12-06T15:09:07Z`.
- Giới hạn: kết quả trên đúng tại lúc chạy lệnh; chạy lại đúng ngày chấm (2026-12-07) vẫn là việc của người đọc (mục 5). Mốc "trước" không có kết quả tương ứng vì trạng thái công khai không nằm trong cây mã.

**1.3 PASS.** Hệ thống quản lý mã nguồn được dùng thật.
- Lệnh, đo ngày 2026-12-06 (16:07 UTC): `git log origin/main --oneline | wc -l` ra `4565`; GitHub Search API (`gh api -X GET search/issues -f q='repo:maiychrus25/OpenCoop-DX-OS is:pr is:merged'`): `is:pr is:merged` = 252, `is:pr is:open` = 2.
- Giới hạn: số commit tính trên lịch sử `main` sau hai lần viết lại ngày 2026-12-06 (mục 4, "Lịch sử Git").

### Tiêu chí 2. Cấp phép PMMN theo giấy phép OSI-approved (10 điểm)

**2.1 PASS (có giới hạn).** Mỗi tệp mã tự khai báo giấy phép bằng `SPDX-License-Identifier`, hoặc tệp `.license` đi kèm, hoặc một dòng có lý do trong danh sách cho phép.
- Bằng chứng: `LICENSE:1` (MIT); `REUSE.toml:7-11` (chú thích phủ toàn kho, MIT); `scripts/license-header-check.py` (kiểm tra, chạy ở
  `.github/workflows/ci.yml:389` trong job "REUSE & Secret Scan", ngay sau `reuse lint` ở `ci.yml:387`); `scripts/license-header-allowlist.txt`;
  `platform/tests/test_license_header_check.py`; `docs/olp-2026/license-compliance.md` (phân loại theo thư mục).
- Lệnh và kết quả:
  - `python3 scripts/license-header-check.py` rút gọn: `tracked files: 5139` / `allowlisted:generated: 2` / `allowlisted:third-party: 24` / `inline: 4586` /
    `other-not-source: 493` / `sidecar: 17` / `sidecar-file: 17` / dòng cuối `OK`.
  - `reuse lint` (reuse 6.3.0, môi trường ảo tạm): `Bad licenses: 0`, `Missing licenses: 0`, `Used licenses: Apache-2.0, BSD-3-Clause, CC-BY-4.0, MIT, OFL-1.1`,
    `Files with copyright information: 5107 / 5107`, `Files with license information: 5107 / 5107`, dòng cuối `Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)`.
  - Mốc "trước", cách làm: đọc mọi blob của `c2e5f1156` bằng `git ls-tree -r` và `git cat-file --batch` (không xuất ra thư mục làm việc, nên không tệp nào bị `.gitignore` làm rơi), rồi áp các hàm `STATES_LICENSE`, `is_source` và quy tắc sidecar của `scripts/license-header-check.py` (bản của cây hiện tại, danh sách cho phép rỗng). Kết quả đọc được: `tracked 5094`, `inline 3980`, `sidecar 2`, `other-not-source 480`,
    630 vi phạm, trong đó 580 tệp chỉ có hai dòng văn xuôi "Copyright (c) 2026 OpenTea Developers / Licensed under the MIT License" (ví dụ `apps/web/src/app/layout.tsx:1-2`,
    `scripts/validate-env.sh:2-3`, `database/schema.sql`, `.github/workflows/ci.yml:1-2` tại `c2e5f1156`) và 50 tệp không có dòng nào (24 tệp khuôn Flutter trong `apps/hub-mobile`,
    `apps/staff-mobile/gradle/wrapper/gradle-wrapper.properties`, `apps/web/next-env.d.ts`, `apps/web/prisma/migrations/migration_lock.toml`, hai tệp `messages_*.properties` của giao diện Keycloak,
    tệp prototype và QA của `docs/masterplan/uiux-v1.0`, hai tệp tham chiếu `docs/masterplan/v0.9/reference/`, `scripts/create-github-issues.ps1`, 10 migration Prisma). Tệp thứ 630 là `ai-models/ollama_setup.sh` (văn xuôi), cùng `ai-models/prompts/export_strategy.md` là hai tệp theo dõi mà `.gitignore` làm rơi khi xuất ra thư mục.
    Một giám khảo đọc văn xuôi đó là "có ghi giấy phép" có thể coi 2.1 đã đạt từ trước; 630 là kết quả của kiểm tra nghiêm hơn của làn A, không phải kết luận của ban tổ chức.
- Giới hạn, nói thẳng (xem thêm mục 4, "2.1"):
  - Kiểm tra không chấp nhận chú thích `REUSE.toml` cho tệp nguồn, nhưng nhận danh sách cho phép (26 tệp: 24 loại `third-party` là tệp khuôn Flutter và Gradle wrapper; 2 loại `generated`: `apps/web/next-env.d.ts`, `apps/web/prisma/migrations/migration_lock.toml`).
  - 17 tệp `.license` (đếm bằng lệnh: `git ls-files '*.license'`): 11 migration Prisma đã áp dụng (không sửa byte vì Prisma tính checksum), `.github/workflows/ci.yml`, `docker/docker-compose.yml`, `docker/docker-compose.release.yml`, `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` (BSD-3-Clause), `miniapps/org-erp/go.sum`, `miniapps/org-hrm/go.sum`.
  - 493 tệp "other-not-source" (không có đuôi mã, không có dòng SPDX trong tệp, không có `.license`) chỉ được phủ bởi nhãn mặc định của `REUSE.toml:7-11`. Phân loại theo đuôi bằng chính các hàm của công cụ (một đoạn Python gọi `tracked_files`, `has_inline_header`, `has_sidecar`, `is_source`; tổng đọc được đúng 493): png 105, md 93, json 67, `.gitkeep` 36, webp 34, jpg 32, txt 22, woff2 14, mp4 12, csv 11, `.gitignore` 8, gif 7, `go.mod` 7, `go.sum` 7, `.dockerignore` 6, `LICENSE` 4, ttf 4, `*.example` 3, `.gitattributes` 3, pdf 3, svg 3, `.replay-base` 3, `.sln` 2, ico 2, và 5 tệp lẻ (`.metadata`, `.lock`, jar, xlsx, `.sha256`). Nhiều loại trong số đó (`go.mod`, `.sln`, svg, `*.example`, markdown, tệp ignore) có thể mang chú thích nhưng chỉ nằm dưới `REUSE.toml`; ảnh, phông, mp4, pdf, json, jar, xlsx, `go.sum` thì không mang được chú thích.
  - Nhãn mặc định đó phủ cả 50 ảnh của dự án (`THIRD_PARTY_NOTICES.md` mục 4, nhóm "Project-owned illustrations and photographs"), 23 biểu tượng logo Flutter, ảnh sản phẩm sinh bằng công cụ tạo ảnh, và các tệp banner, GIF, ảnh chụp mới. Với 50 ảnh đó, nhãn MIT đi theo lời xác nhận sở hữu của chủ dự án (2.2); với các tệp còn lại (logo Flutter, ảnh sản phẩm sinh bằng công cụ tạo ảnh, banner, GIF, ảnh chụp), nhãn MIT chỉ là nhãn mặc định, không phải bằng chứng.
  - Kiểm tra là kiểm có dòng khai báo, không kiểm nội dung dòng đó đúng chủ bản quyền; chủ bản quyền không đồng nhất (xem 2.2).
  - Kết quả CI (lượt `47660788844`, CI Quality Gate, commit `0a0cef4d239beb02eb229abd7f77bed1fa494edd`, conclusion `success`, đọc bằng `gh run view 47660788844 --repo maiychrus25/OpenCoop-DX-OS --json jobs`): job "REUSE & Secret Scan" `success`, trong đó các bước "REUSE compliance", "Licence header check (every source file states its own licence)" và "Secret scan (gitleaks)" đều `success`.

**2.2 PASS.** Cơ sở: với mã của dự án, các kiểm tra nêu dưới đây (đánh giá bằng đọc, không có công cụ nào chứng minh "không tương thích"); với 50 ảnh minh hoạ và ảnh chụp của dự án, lời xác nhận sở hữu của chủ dự án ngày 2026-12-06 và khai báo MIT của `REUSE.toml` đi theo lời đó. Giấy phép của mã dự án là MIT; các giấy phép khác trong cây
(Apache-2.0, BSD-3-Clause, CC-BY-4.0, OFL-1.1) đều cho phép phân phối cùng mã MIT; thành phần copyleft chạy như dịch vụ riêng, không sao chép mã vào cây.
- Bằng chứng: `LICENSES/` (5 văn bản); `DEPENDENCIES.md:127` (PostGIS GPL-2.0-or-later), `:134` (ClamAV GPL-2.0), `:154` (psycopg LGPL-3.0, liên kết động, không sửa),
  `:218` (poppler-utils, chạy như chương trình riêng), `:132` (n8n Sustainable Use License, không OSI), `:415` (fsfe/reuse-action GPL-3.0-or-later, chỉ CI);
  `docs/olp-2026/license-compliance.md` mục 4 và 5; `docker/docker-compose.yml:268` (`profiles: ["workflow"]` của n8n); `docs/adr/0008-n8n-optional-component.md`.
- Lệnh: `git grep -I -l -e "GNU General Public License" -e "GNU Lesser General" -e "GPL-" -e "AGPL"` trả về 15 tệp, đều là tài liệu (`DEPENDENCIES.md`, `README.en.md`,
  `docs/...`), `docker/docker-compose.yml` (một dòng chú thích), `platform/builder/allowed-requirements.txt`, `platform/cli/dxos_cli/manifest.py` (danh sách mã giấy phép). Không có tệp văn bản giấy phép GPL, LGPL hay AGPL nào trong cây (`ls LICENSES` ra 5 tệp). Thành phần EPL: Mosquitto (`DEPENDENCIES.md:140`, EPL-2.0, dịch vụ riêng) và JUnit 4 (`DEPENDENCIES.md:395`, EPL-1.0, phụ thuộc kiểm thử của `apps/staff-mobile`, không vào sản phẩm chạy).
- Dữ liệu tham chiếu biên soạn từ nguồn công khai, chỉ nằm dưới nhãn MIT mặc định: `docs/templates/para-tea-cooperative/3-resources/tea-region-data/*.csv` (cột `nguon` chứa URL, ví dụ dòng đầu của `tea-regions.csv`), `platform/demo/reference/*/reference.json` và `SOURCES.md` (nguồn được liệt kê; chỉ `rice/SOURCES.md` có câu "no site stated reuse terms unless noted"; `lychee/SOURCES.md` ghi "no site stated terms of use on the pages read"; ba tệp còn lại không có câu nào như vậy). Nguồn gốc có ghi; giấy phép của nguồn không ghi. Đây là điểm mở của 2.2 (dữ liệu).
- n8n: dịch vụ nằm ở profile `workflow`, nên `make platform-up` và `make up-core` không khởi động nó; `docker compose up` trần cũng không (profile tắt), nhưng không nên dùng vì không chạy migration (`docs/dev-setup.md`). Nguồn: ADR 0008 và `CHANGELOG.md` mục `[2.0.0]`. Lượt CI `47660788844` (job "Platform Smoke Test") có bước "Core Without n8n" `success` (kiểm: không container nào dùng ảnh n8n, không có khoá API LLM ngoài).
- Giới hạn (xem mục 4 "2.2"): (1) đánh giá tương thích là đọc, không phải kết quả công cụ; (2) cài mini-app `tea-shop` hoặc `hello-node` khi n8n tắt vẫn kéo ảnh n8n để nhập workflow (ADR 0008, mục "Cái gì cần n8n"); (3) 50 ảnh trong nhóm "Project-owned illustrations and photographs" của `THIRD_PARTY_NOTICES.md` mục 4: chủ dự án (chủ bản quyền) xác nhận ngày 2026-12-06 "những ảnh này đều thuộc sở hữu" và, lúc 23:08 cùng ngày, "50 ảnh là có nguồn gốc và sở hữu" (nguyên văn như người điều phối chuyển lại; người viết không tự đọc lời nhắn gốc). Cơ sở của dòng PASS này là lời khai của chủ bản quyền, không phải một phép đo từ kho; `REUSE.toml:7-11` khai chúng là MIT, `2026 OpenTea Developers`. Lời xác nhận chỉ nói về 50 ảnh đó. Phần còn lại giữ giới hạn đã ghi: 23 biểu tượng logo Flutter của tệp khuôn là nhãn của bên thứ ba (`THIRD_PARTY_NOTICES.md` mục 4); dữ liệu tham chiếu biên soạn từ nguồn công khai (đoạn trên); các tệp banner, README và GIF sơ đồ do chủ dự án cung cấp hoặc do dự án vẽ (`docs/timelines/2026-12-06.md` mục "[17:07]" và PR 335, theo `THIRD_PARTY_NOTICES.md` mục 4); (4) ba ứng dụng `apps/staff-desktop`, `apps/staff-mobile`, `apps/tea-iot` ghi chủ bản quyền "Vu Dinh Dat" (MIT, `apps/*/LICENSE:3`), khác `LICENSE:3` ("OpenTea Developers"), cùng giấy phép nên không mâu thuẫn; (5) tệp khuôn `flutter create` trong `apps/hub-mobile` được xếp BSD-3-Clause: quyết định chờ chủ dự án duyệt; chưa xác minh từ kho này rằng mã sinh ra từ khuôn thuộc BSD-3-Clause (`docs/olp-2026/license-compliance.md` mục 7).

**2.3 PASS.** Có thông báo giấy phép cho người đọc kho và trong từng tệp.
- Bằng chứng: `README.md:19` (huy hiệu), `README.md:250`, `README.md:317-319` (mục "Giấy phép và ghi nhận": MIT, danh mục `DEPENDENCIES.md`, n8n và LLM ngoài là tuỳ chọn không OSI); `README.en.md:115-119` (mục "Licensing Transparency"); `LICENSE:1-3`; tiêu đề SPDX trong tệp (mục 2.1).
- Lệnh: `grep -n "Giấy phép và ghi nhận" README.md` ra `317:## Giấy phép và ghi nhận` (ở mốc "trước", mục giấy phép của `README.md` là dòng 556: `## 📜 Giấy phép và thành phần OSI`).

**2.4 PASS.** Bản sao toàn văn giấy phép nằm trong kho và trong gói triển khai.
- Bằng chứng: `LICENSE` (21 dòng, văn bản MIT đầy đủ, chứa câu `THE SOFTWARE IS PROVIDED "AS IS"` và kết thúc ở `SOFTWARE.`); `LICENSES/MIT.txt`, `Apache-2.0.txt`, `BSD-3-Clause.txt`, `CC-BY-4.0.txt`, `OFL-1.1.txt`; `scripts/package-release.sh` đưa `LICENSE` và `LICENSES` vào `BUNDLE_PATHS`.
- Lệnh: `reuse lint` (kết quả ở 2.1) báo `Missing licenses: 0`, `Unused licenses: 0`.
- Giới hạn: `LICENSES/BSD-3-Clause.txt` chỉ mới có ở làn A; ở mốc "trước" `LICENSES/` có 4 tệp (không có BSD-3-Clause). Ở mốc đó không tệp nào khai `BSD-3-Clause` (`git grep -l "SPDX-License-Identifier: BSD-3-Clause" c2e5f1156` không ra tệp nào; các tệp khuôn mang nhãn MIT/OpenTea), nên lỗi là cái nhãn, không phải thiếu văn bản giấy phép (xem `git ls-tree -r c2e5f1156 --name-only | grep '^LICENSES/'`).

### Tiêu chí 3. Có ít nhất một bản phát hành (5 điểm)

**3.1 PASS.** Có phát hành, bản đầu tạo trước hạn nộp.
- Lệnh, đo ngày 2026-12-06 (16:07 UTC): `gh api repos/maiychrus25/OpenCoop-DX-OS/releases --paginate` ra 52 bản phát hành, trong đó `models-2026.11` là bản đánh dấu prerelease (chứa mô hình `.keras` và `.onnx`, không phải bản sản phẩm); bản cũ nhất `v1.2.0` ngày 2026-11-07T18:03:52Z, bản mới nhất `v2.0.0` ngày 2026-12-06T15:56:19Z. `gh api repos/maiychrus25/OpenCoop-DX-OS/releases/latest --jq .tag_name` ra `v2.0.0`.
  `gh release view v2.0.0 --repo maiychrus25/OpenCoop-DX-OS --json tagName,publishedAt,isDraft,isPrerelease`: `tagName v2.0.0`, `publishedAt 2026-12-06T15:56:19Z`, `isDraft false`, `isPrerelease false`.
- Điều kiện này đã đạt nhờ các bản có sẵn từ 2026-11-07, và bản dự thi 2.0.0 nay có thật. Giới hạn của chính bản 2.0.0: lệnh ở `README.md:174`, `:178`, `:192` (`git checkout v2.0.0`, `make demo-up OPENTEA_VERSION=2.0.0`, `export OPENTEA_VERSION=2.0.0`) trỏ tới thẻ và phiên bản đã có; người viết không chạy chúng (cấm `make` và Docker), bằng chứng chạy là các lượt ở 4.5.

**3.2 PASS.** Phát hành theo phiên bản SemVer.
- Bằng chứng: `.github/workflows/release.yml` (chạy khi đẩy thẻ `v*.*.*`; bước `verify` gọi `scripts/release-notes.sh`, dòng 17 từ chối phiên bản không phải SemVer, đối chiếu `apps/web/package.json:3` và `CHANGELOG.md`); `CHANGELOG.md` dùng "Semantic Versioning" (dòng 6).
- Lệnh, đo ngày 2026-12-06: `git tag -l 'v*' | sort -V | sed -n '1p;$p'` ra `v1.2.0` và `v2.0.0`; `git tag -l 'v*' | wc -l` ra `54`; `git tag | wc -l` ra `55`; `gh api repos/maiychrus25/OpenCoop-DX-OS/tags --paginate --jq '.[].name' | wc -l` ra `55` thẻ, trong đó 54 thẻ `v*` và một thẻ `models-2026.11`. `git rev-parse 'v2.0.0^{commit}'` ra `0a0cef4d239beb02eb229abd7f77bed1fa494edd`, bằng `git rev-parse origin/main`.
- Thẻ `v2.0.0` có chú thích (`git cat-file -t v2.0.0` ra `tag`) và khớp `apps/web/package.json:3` (`2.0.0`) và `CHANGELOG.md:10`; workflow Release trên thẻ chạy xong `success` (lượt `47665140201`, 35 job).

**3.3 PASS (có ngoại lệ).** Tệp phát hành do dự án tạo là `.tar.gz`, `SHA256SUMS` và SPDX JSON.
- Lệnh: `gh release view v2.0.0 --repo maiychrus25/OpenCoop-DX-OS --json assets --jq '.assets[]|[.name,.size]'` ra bốn tệp: `opencoop-dx-os-2.0.0-source.tar.gz` (37278485 byte), `opencoop-dx-os-2.0.0-deploy.tar.gz` (1672873 byte), `SHA256SUMS` (285 byte), `source.spdx.json` (2607891 byte). Không có `.zip`, `.rar` hay `.arj`.
- Tải về thư mục trống ngoài kho (`gh release download v2.0.0 --repo maiychrus25/OpenCoop-DX-OS --dir <thư-mục-trống>`) rồi `shasum -a 256 -c SHA256SUMS` ra `opencoop-dx-os-2.0.0-source.tar.gz: OK`, `opencoop-dx-os-2.0.0-deploy.tar.gz: OK`, `source.spdx.json: OK`. `file` báo cả hai tệp nén là `gzip compressed data`. Tệp tải về được coi là dữ liệu, chỉ đọc danh sách (`tar -tzf`), không chạy gì từ chúng.
  - Gói triển khai: một thư mục gốc `opencoop-dx-os-2.0.0-deploy`, 827 mục; có `LICENSE`, `README.md`, `CHANGELOG.md`, `THIRD_PARTY_NOTICES.md`, `DEPENDENCIES.md`, `docs/upgrading.md`, `download-model.sh` (đã kiểm từng tên trong danh sách `tar -tzf`).
  - Gói nguồn: một thư mục gốc `opencoop-dx-os-2.0.0-source`, 6719 mục.
  - `source.spdx.json`: JSON, `spdxVersion` `SPDX-2.3`, 1045 gói (`packages`), 54 tệp (`files`; đọc bằng `python3 -I`).
- Đếm trên cả 52 bản (đọc `assets[].name` từ `releases?paginate`, ngày 2026-12-06): đuôi `gz` 52 (50 bản cũ mỗi bản một tệp, cộng hai tệp của `v2.0.0`), `SHA256SUMS` 52, `keras` 2, `onnx` 1, `json` 1 (chỉ `source.spdx.json` của `v2.0.0`; `with spdx 1`). Hai mô hình và một giọng đọc nằm ở bản `models-2026.11`. Không bản nào có `.zip`, `.rar` hay `.arj` do dự án tải lên. Các bản trước 2.0.0 dùng tên `opentea-dx-os-<phiên bản>.tar.gz` (ví dụ `v1.46.0`: `opentea-dx-os-1.46.0.tar.gz` và `SHA256SUMS`); từ 2.0.0 tên là `opencoop-dx-os-<phiên bản>-source.tar.gz` và `-deploy.tar.gz`.
- Bản mô hình `models-2026.11` (prerelease, không phải bản sản phẩm) có `leaf_disease_model.keras`, `tea_leaf_model.keras`, `vi_VN-vais1000-medium.onnx` và `SHA256SUMS`. Định dạng `.keras` là vùng chứa zip: 4 byte đầu của `tea_leaf_model.keras` (đọc bằng `curl -sL -r 0-3 <url> | xxd`, đo lại ngày 2026-12-06) là `504b 0304` (`PK..`). Đây là ngoại lệ có thật của bản mô hình, không phải của bản sản phẩm.
- Ngoại lệ: GitHub tự thêm liên kết "Source code (zip)" và "Source code (tar.gz)" vào mọi trang phát hành, không tắt được; dự án không kiểm soát được. Ban tổ chức có thể đếm liên kết zip đó.

### Tiêu chí 4. Cài đặt, dịch từ mã nguồn (10 điểm)

**4.1 PASS.** Có hướng dẫn dịch từ mã nguồn.
- Bằng chứng: `README.md:165-222` (mục "Bắt đầu nhanh": yêu cầu Git, Docker, Docker Compose 2.24+, Make; mục 2 "Biên dịch và chạy từ mã nguồn" là `bash download-model.sh`, `make platform-up`, `make web-up`); `docs/dev-setup.md:5-30` (yêu cầu hệ thống và các bước); `README.en.md` (mục Quick Start).
- Lệnh: `python3 scripts/check-doc-links.py` ra `check-doc-links: 0 broken link(s)` (liên kết nội bộ của các tài liệu này còn sống).
- Dựng từ mã nguồn trên máy sạch: người viết không chạy (cấm chạy `make` và Docker). Bằng chứng gián tiếp: lượt CI `47660788844` (commit phát hành `0a0cef4d2…`) có job "Platform Smoke Test" (dùng `make platform-up`, bước "Seed Demo Data" dùng `make demo-base-seed`) và "Production Build" đều `success`. Lượt CI đó chưa chứng minh đường "máy chủ không có Node": job "Platform Smoke Test" cài Node (`ci.yml:556`, bước "Setup Node.js") và chạy `npm ci` (`ci.yml:562`, bước "Install dependencies") trên máy chạy trước `make platform-up` (`ci.yml:584`). Không có bằng chứng nào trong cây cho đường đó; lời trong `docs/dev-setup.md:6` ("không cần `node_modules`... ở shell của máy") là khẳng định của tài liệu, chưa có lượt chạy xác nhận.
- Mốc "trước": `README.md` của `c2e5f1156` dùng `cd apps/web && npm run seed` ở Quick Start (cần Node trên máy); nay dùng `make demo-base-seed` trong container (`docs/dev-setup.md:21-26`).

**4.2 PASS.** Cấu hình không bằng cách sửa tệp header.
- Bằng chứng: cây không có tệp `*.h` hay `*.hpp` nào của dự án ngoài tệp cầu nối `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` do Flutter sinh (một dòng `#import`); không có `config.h`. Cấu hình bằng tệp môi trường sao từ mẫu: `.env.example`, `docker/.env.local.example` (`README.md:175-176`).
- Lệnh: `git ls-files '*.h' '*.hpp' '*.c' '*.cpp'` chỉ ra tệp cầu nối trên.

**4.3 PASS.** Cấu hình được trước khi dịch và chạy.
- Bằng chứng, tên biến người dựng đặt (chỉ ghi tên, không ghi giá trị): trong `docker/.env.local.example`: `DATABASE_URL`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `KEYCLOAK_DB_PASSWORD`, `AUTH_SECRET`, `KEYCLOAK_CLIENT_ID`, `KEYCLOAK_CLIENT_SECRET`, `AUTH_URL`, `KC_PUBLIC_ISSUER`, `KEYCLOAK_ADMIN`, `KEYCLOAK_ADMIN_PASSWORD`, `HASURA_GRAPHQL_ADMIN_SECRET`, `MINIO_ACCESS_KEY`, `MINIO_SECRET_KEY`, `DXOS_MQTT_DEVICES`, `DXOS_MQTT_INGEST_PASSWORD`, `OLLAMA_MODEL`, và các công tắc `DXOS_*` (mặc định tắt, ví dụ `DXOS_EXTERNAL_LLM`);
  trong `.env.example`: `OLLAMA_MODEL`, `DXOS_EXTERNAL_LLM`, `DATABASE_URL`, `AUTH_SECRET` và các công tắc `DXOS_*`;
  biến của Make và compose: `COMPOSE_PROJECT_NAME` (`Makefile:5`), `OPENTEA_VERSION` và `OPENTEA_IMAGE_PREFIX` (`docker/docker-compose.release.yml:19`), `DEMO_PASSWORD` (`Makefile:114`), `DXOS_BUILDER_TOOLS` (`platform/builder/Dockerfile:8`; giá trị mặc định và một công cụ lập trình độc quyền chỉ cài khi người dựng chọn: `platform/builder/Dockerfile:14-15`, `DEPENDENCIES.md:348`).
- Lệnh: `grep -c -E "^[A-Z_]+=" .env.example docker/.env.local.example` (đếm các biến của hai tệp mẫu).
- Giới hạn: người dựng phải tự điền các giá trị bí mật; mẫu để giá trị giả. Compose của bản phát hành từ chối khởi động khi thiếu (rỗng) `OPENTEA_VERSION`, `KEYCLOAK_CLIENT_SECRET`, `AUTH_URL`, `DXOS_INTERNAL_GATEWAY_SECRET`, `DXOS_TELEGRAM_CALLBACK_KEY` (các biểu thức `:?` ở `docker/docker-compose.release.yml:19`, `:22`, `:23`, `:129`, `:130`). Các biến khác (ví dụ mật khẩu MQTT bắt đầu bằng `change_me`) do dịch vụ tương ứng từ chối, theo ghi chú phát hành do `release.yml` sinh.

**4.4 PASS (phần lõi; ngoại lệ: Xcode/iOS, Windows/WPF, Android SDK; giới hạn: không có job CI nào dựng `apps/hub-mobile`, `apps/staff-mobile`, `apps/tea-iot`).** Công cụ dựng lõi là công cụ nguồn mở có tên tuổi; trên đường "Bắt đầu nhanh" không có trình biên dịch tự tạo.
- Công cụ và giấy phép, đọc từ tệp LICENSE của upstream ngày 2026-12-06 (một đoạn Python tải `raw.githubusercontent.com/<kho>/<nhánh>/LICENSE`):

  | Phần dựng | Công cụ | Giấy phép (dòng đầu tệp upstream) |
  |-----------|---------|-----------------------------------|
  | Mọi thứ trong container | Docker Engine (`moby/moby`) / Docker Compose (`docker/compose`) / BuildKit (`moby/buildkit`) | Apache License 2.0 (cả ba) |
  | `Makefile` | GNU Make | GPL-3.0 (`COPYING`, mirror `mirror/make`) |
  | `apps/web`, mini-app Node | Node.js, npm | Node.js: văn bản "Node.js is licensed for use as follows" (MIT). npm: dòng gộp "Node.js, npm, git (Ubuntu packages)" ở `DEPENDENCIES.md:350` ghi MIT, Artistic-2.0, GPL-2.0 (catalogue không tách riêng từng công cụ; người viết không đọc tệp giấy phép của kho `npm/cli`) |
  | `platform/*`, `apps/disease-api`, `platform/cli` | Python (CPython), pip | CPython: tệp `LICENSE` mở đầu "A. HISTORY OF THE SOFTWARE" (PSF). pip: catalogue không ghi giấy phép của pip và người viết không đọc tệp giấy phép của `pypa/pip`: không rõ với người viết |
  | Mini-app Go (`miniapps/coop-*`, `shrimp-farm`, ...) | Go | BSD-3-Clause ("Copyright 2009 The Go Authors") |
  | `apps/staff-mobile` | Gradle | Apache License 2.0 |
  | `apps/hub-mobile` | Flutter SDK | BSD-3-Clause ("Copyright 2014 The Flutter Authors") |
  | `apps/staff-desktop`, `apps/tea-iot` | .NET SDK, WPF | MIT (`dotnet/sdk`, `dotnet/wpf`) |

- `make platform-up` chạy `dxos-cli gateway-sync` trong một container (`Makefile:21-23`): đó là công cụ của chính dự án (MIT, mã trong `platform/cli`) nằm trên đường khởi động đã tài liệu hoá; nó sinh các route cho gateway và không biên dịch gì. `./dxos` (tiêu đề SPDX ở `dxos:2-3`) là CLI vận hành của dự án trên máy chủ: không bước nào của "Bắt đầu nhanh" mục 2 (`bash download-model.sh`, `make platform-up`, `make web-up`) gọi nó trực tiếp, nhưng các mục tuỳ chọn sau đó (`make demo-up`, `make demo-seed-*`, cài mini-app) có gọi (`Makefile:109`, `:132`; `README.md` mục "Phát triển ứng dụng trên OpenCoop"). Nó không phải trình biên dịch.
- Ngoại lệ: (a) bản dựng iOS của `apps/hub-mobile` cần Xcode, là phần mềm đóng của Apple; (b) `apps/staff-desktop/src/TeaStaff.Desktop` và `apps/tea-iot/src/TeaIot.App` nhắm `net10.0-windows` với WPF (`*.csproj`, `UseWPF`), chỉ dựng được trên Windows; (c) Docker Desktop (bản cho máy cá nhân) có điều khoản riêng, nhưng Docker Engine và Compose là Apache-2.0: người dựng trên Linux không cần Docker Desktop; (d) bản dựng Android của `apps/staff-mobile` (`app/build.gradle.kts:11`, `compileSdk = 37`) và của `apps/hub-mobile` (`android/app/build.gradle.kts:13`, `compileSdk = flutter.compileSdkVersion`) cần Android SDK, phát hành theo điều khoản của Google, không phải giấy phép OSI (người viết không đọc lại điều khoản đó trong lần kiểm này).
- Không có job CI nào dựng `apps/hub-mobile`, `apps/staff-mobile` hay `apps/tea-iot`: `grep -n -E "apps/(hub-mobile|staff-mobile|tea-iot)" .github/workflows/*.yml` chỉ ra `ci.yml:375` (kiểm checksum của `gradle-wrapper.jar`) và `ci.yml:526` (đó là `miniapps/hub-mobile`, một thư mục khác). Chỉ `apps/staff-desktop` có job dựng (`.github/workflows/staff-apps.yml:34`, `windows-latest`, `dotnet build` rồi `dotnet test`). Workflow "Staff Apps" (`staff-apps.yml`) chỉ có một job, `staff-desktop`, chạy trên `apps/staff-desktop` (`AppManageStaff.sln`); trong các ứng dụng `hub-mobile`, `staff-mobile`, `tea-iot` và `staff-desktop`, chỉ `staff-desktop` có bản dựng trong CI. Ba ứng dụng kia không có bản dựng trong CI (`apps/staff-mobile` chỉ có phép kiểm checksum của jar).

**4.5 PASS (lõi và web chạy từ gói triển khai tải về, giải nén ngoài mọi bản checkout; giới hạn: `./dxos` và dịch vụ `dxos-cli` cần bản checkout, nên không cài được mini-app từ gói giải nén).** Bằng chứng: Release Acceptance `47670797469` (`pull_version=2.0.0`, bắt đầu trên `main`, `headSha` `0a0cef4d239beb02eb229abd7f77bed1fa494edd`), job "Run the published release from its downloaded bundle (no checkout)" (job `146149234444`) kết luận `success`.
- Điều có trong cây: gói triển khai do `scripts/package-release.sh` tạo (`opencoop-dx-os-<phiên bản>-deploy.tar.gz`) chứa cấu hình, dữ liệu, toàn bộ `platform/`, `apps/web/prisma`, tệp compose, `docs/upgrading.md` (`BUNDLE_PATHS`), không có mã ứng dụng web. `docker/docker-compose.release.yml` chạy bằng ảnh dựng sẵn (dòng 19: `image: ${OPENTEA_IMAGE_PREFIX:-ghcr.io/maiychrus25/opencoop-dx-os}-web:${OPENTEA_VERSION...}`).
- Phép kiểm tĩnh của `platform/tests/test_core_without_n8n.py:62-71` kiểm rằng mọi thư mục máy chủ mà một dịch vụ chạy của stack bản phát hành gắn vào đều nằm trong `BUNDLE_PATHS`, không nằm trong `apps/` hay `miniapps/`. Nó loại trừ có chủ đích `dxos-cli`, các dịch vụ giả của kiểm thử và `dxos-builder*` (dòng 63-68), và ghi một KNOWN GAP: `dxos-cli` gắn `../miniapps` và `../apps/web/package.json` (`docker/docker-compose.yml:925-927`) mà `BUNDLE_PATHS` không có.
- Điều đó khớp với tệp: `BUNDLE_PATHS` không có `dxos`, `Makefile` hay `miniapps/`. `dxos` dùng đường dẫn tương đối `docker/docker-compose.yml` (`dxos:24`) và `cd "$ROOT"` trước các lệnh con (`dxos:876-950`). Vậy trong một thư mục giải nén từ gói triển khai không có `./dxos`: cài mini-app, bật tác tử, nhân viên, Telegram, Zalo, đăng ký sự kiện qua `./dxos` chỉ làm được từ bản checkout hoặc gói nguồn. Các lệnh `docker compose` trong `docs/upgrading.md` (mục "Triển khai một bản phát hành") là đường dành cho gói triển khai.
- Điều job đó làm (đọc `.github/workflows/release-acceptance.yml`, job `bundle-outside-source` và nhật ký của chính lượt chạy): không có bước `actions/checkout`; tải các tệp của bản `2.0.0` đã phát hành, kiểm `SHA256SUMS`, giải nén `opencoop-dx-os-2.0.0-deploy.tar.gz` vào thư mục tạm của máy chạy, kéo mười ảnh GHCR đã phát hành (không dựng ảnh nào), sinh `docker/.env.local` từ tệp mẫu của chính gói với bí mật ngẫu nhiên, khởi động stack bằng `docker-compose.release.yml` từ thư mục gói, rồi chạy `platform/tests/release-acceptance.sh` mà gói mang theo. Các bước "Download the release assets, check SHA256SUMS, unpack the bundle", "Pull the published images", "Start the stack from the bundle folder", "Probe the running program", "Run the bundle's own release-acceptance.sh" và "Job summary" đều `success` (`gh api repos/maiychrus25/OpenCoop-DX-OS/actions/jobs/146149234444 --jq '.steps[]|[.number,.name,.conclusion]'`); job chạy từ `2026-12-06T16:04:51Z` đến `2026-12-06T16:11:19Z`.
- Các dòng đọc được trong nhật ký (`gh api --allow-escape-sequences repos/maiychrus25/OpenCoop-DX-OS/actions/jobs/146149234444/logs`, rút gọn):
  - `opencoop-dx-os-2.0.0-deploy.tar.gz: OK` (cùng `opencoop-dx-os-2.0.0-source.tar.gz: OK` và `source.spdx.json: OK` của lệnh `sha256sum -c`).
  - `BUNDLE_DIR: /home/runner/work/_temp/bundle/opencoop-dx-os-2.0.0-deploy`: thư mục làm việc là thư mục giải nén trong thư mục tạm của máy chạy, không phải bản checkout; mã của job chạy `git rev-parse --is-inside-work-tree` ở đó và dừng nếu nó thành công.
  - Mã của bước "Probe the running program" có phép kiểm `grep -qx n8n` trên danh sách dịch vụ đang chạy, dừng với "n8n is running; the bundle job must not start it"; bước đó `success`, tức n8n không chạy.
  - `Release Acceptance: all probes passed`; số dòng bắt đầu bằng `PASS` trong nhật ký là `54` (ví dụ `PASS keycloak runs start, not start-dev`, `PASS web /api/health answers 200`, `PASS web /login answers 200`, `PASS user is locked after 5 wrong passwords`); không có dòng nào bắt đầu bằng `FAIL`.
  - Các dòng tóm tắt của job (`GITHUB_STEP_SUMMARY`) không đọc được từ nhật ký; mọi dòng trích trên là từ nhật ký. Người viết đọc khi hai job khác của lượt chạy (diễn tập nâng cấp và "Boot release stack and probe") còn đang chạy; kết luận ở đây chỉ nói về job gói tải về.
- Tiền lệ: cùng job đã `success` hai lần trên bản `1.46.0` đã phát hành (lượt `47644441432` và `47645378244`, trên nhánh làm việc); người viết không đọc lại hai lượt đó, ghi theo phiếu giao việc.
- Giới hạn: (1) job chứng minh Core và web chạy từ gói, không chứng minh mini-app cài được từ gói: `./dxos` và `dxos-cli` cần bản checkout (`BUNDLE_PATHS` không có `dxos`, `Makefile`, `miniapps/`; phép kiểm tĩnh ghi KNOWN GAP ở trên); (2) đó là máy chạy của GitHub, không phải máy sạch của giám khảo; (3) người viết không tự chạy lại gói trên máy của mình (cấm Docker).
- Lệnh một giám khảo có thể chạy: `gh release download v2.0.0 --repo maiychrus25/OpenCoop-DX-OS --dir <thư-mục-trống>`, `sha256sum -c --ignore-missing SHA256SUMS`, giải nén `opencoop-dx-os-2.0.0-deploy.tar.gz` ở thư mục khác, làm theo mục "Triển khai một bản phát hành" của `docs/upgrading.md`.

### Tiêu chí 5. Sử dụng thư viện và gói đính kèm (10 điểm)

**5.1 PASS (giới hạn: Python chỉ ghim trực tiếp, NuGet/Gradle không có tệp khoá, psycopg[binary] mang libpq/OpenSSL riêng).** Phụ thuộc lấy từ trình quản lý gói và ảnh upstream, có tệp khoá cho npm, Dart, Go; kho không chép sẵn thư viện.
- Lệnh: `git ls-files | grep -ciE '\.min\.(js|css)$|/vendor/|/third_party/|/node_modules/'` ra `0`. Tệp khoá có trong cây: `apps/web/package-lock.json` (1), `apps/hub-mobile/pubspec.lock` (1), `go.sum` (9). Python: `requirements*.txt` (35 tệp, trong đó 16 tệp `requirements.txt`) ghim trực tiếp bằng `==`, không phải tệp khoá. Không có `packages.lock.json` (NuGet) và không có tệp khoá Gradle: `git ls-files | grep -E "packages\.lock\.json|gradle\.lockfile"` không ra dòng nào.
- `DEPENDENCIES.md` liệt kê từng phụ thuộc trực tiếp kèm phiên bản và giấy phép; `scripts/check-dependencies-doc.py` (CI: `ci.yml:370`) kiểm mọi phụ thuộc trực tiếp của 52 tệp khai báo có trong catalogue.
  Lệnh: `python3 scripts/check-dependencies-doc.py` ra `OK: 0 direct dependencies missing from DEPENDENCIES.md (52 manifests read)`.
  Mốc "trước" (cùng kiểm tra trên cây `c2e5f1156`): `FAIL: 9 direct dependencies missing from DEPENDENCIES.md (52 manifests read)`: 7 gói `@types/*` (`apps/web/package.json`), `coverlet.collector` (`apps/staff-desktop/tests/...csproj`), `rsc.io/qr` (`miniapps/dragon-fruit/go.mod`, `miniapps/org-erp/go.mod`, `miniapps/shrimp-farm/go.mod`).
- Ảnh container cố định theo thẻ phiên bản (ví dụ `docker/docker-compose.yml:78` `quay.io/keycloak/keycloak:24.0.5`, `:372` `chrislusf/seaweedfs:4.50`, `:397` `clamav/clamav-debian:1.4.6`), không dùng `latest` (`grep -n latest docker/docker-compose.yml` không ra dòng nào).
- Giới hạn: các tệp `requirements*.txt` ghim phụ thuộc trực tiếp bằng `==`, không có mã băm (`--hash`: không tìm thấy) và không ghim phụ thuộc bắc cầu; NuGet và Gradle ghim phiên bản trong manifest (xem `THIRD_PARTY_NOTICES.md` mục đầu). `psycopg[binary]` (có trong 15 tệp `*.txt`/`*.toml`, ví dụ `platform/scanner/requirements.txt:5`) là bánh xe mang theo libpq và OpenSSL riêng thay vì dùng bản của hệ thống, nên điều kiện 5.1 chỉ đúng cho phần lớn phụ thuộc. Ảnh nền cố định theo thẻ, không theo digest (`apps/web/Dockerfile:4` và `:16` dùng `node:20-alpine`, thẻ trôi theo bản vá); `apps/web/Dockerfile:10` dùng `npm install`, không phải `npm ci`, có chủ đích (CHANGELOG ghi lý do: SWC tuỳ chọn), `npm ci` ở đó chưa kiểm; `scripts/check-dependencies-doc.py` không đọc `apps/staff-mobile/gradle/libs.versions.toml`, Dockerfile, compose, gói apt: các phần đó do người giữ bằng tay (`DEPENDENCIES.md:9-13`).

**5.2 PASS (có ngoại lệ: phông, dữ liệu tham chiếu, jar của Gradle).** Điều kiện hỏi về cái bản phát hành mang theo. Không có thư viện của dự án khác được chép vào cây; phần đính kèm có khai báo.
- Bằng chứng: `THIRD_PARTY_NOTICES.md` (9 mục: phông, Gradle wrapper, tệp khuôn Flutter/Xcode/Android, ảnh/video/bản vẽ, tệp thử nghiệm, tệp khoá, mô hình AI không đính kèm, thứ cố ý không đính kèm, SBOM). `docs/olp-2026/license-compliance.md` mục 4.
- Gói triển khai (`BUNDLE_PATHS` của `scripts/package-release.sh`) mang theo từ dự án khác: phông Be Vietnam Pro dưới `docker/keycloak/themes/agrimarket/login/resources/fonts` (OFL-1.1), `ai-models/class_names.txt` (MIT, nguồn ICTU-OpenAgri), `piper-voices/vi_VN-vais1000-medium.onnx.json` (CC-BY-4.0), năm tệp `platform/demo/reference/*/weather.csv` (`git ls-files 'platform/demo/reference/*/weather.csv'` ra 5 tệp: dragon-fruit, lychee, rice, shrimp, tea; CC-BY-4.0, Open-Meteo); cả bốn mục có mặt trong cây (đã kiểm bằng `ls`). Gói nguồn (`-source.tar.gz`) là mọi tệp của cây nên còn mang theo phông ở ba thư mục khác, `gradle-wrapper.jar` và các tệp khuôn. Các ảnh GHCR chứa gói npm và pip cài nguyên vẹn từ registry của chúng (không sửa), theo `DEPENDENCIES.md`.
- Những gì đính kèm trong cây: (a) phông Be Vietnam Pro (18 tệp, OFL-1.1, bốn thư mục; bản woff2 của `site/` lấy từ `@fontsource/be-vietnam-pro` 5.3.0, `THIRD_PARTY_NOTICES.md:16-20`); (b) `apps/staff-mobile/gradle/wrapper/gradle-wrapper.jar`, `gradlew`, `gradlew.bat` (Apache-2.0, của Gradle); (c) tệp khuôn `flutter create` (37 tệp, BSD-3-Clause, quyết định chờ chủ dự án duyệt) và một tệp khuôn WPF (`AssemblyInfo.cs`); (d) bốn mục của gói triển khai ở trên.
- Nguồn của các ảnh, banner và GIF thuộc điều kiện 2.2, không thuộc điều kiện này.
- Số `210` cũ ở `THIRD_PARTY_NOTICES.md` đã sửa thành `225` và các nhóm đã đếm lại (commit của vòng này); `git ls-files | grep -ciE '\.(png|jpg|...)$'` với danh sách đuôi của chính tệp đó ra `225`.

**5.3 PASS (có ngoại lệ).** Gói đính kèm nguyên vẹn, trừ tệp khuôn mà dự án sửa tiếp và phông đổi định dạng.
- `gradle-wrapper.jar`: SHA-256 đo trực tiếp: `shasum -a 256 apps/staff-mobile/gradle/wrapper/gradle-wrapper.jar` ra `7d3a4ac4de1c32b59bc6a4eb8ecb8e612ccd0cf1ae1e99f66902da64df296172`. Giá trị Gradle công bố (`curl -sL https://services.gradle.org/distributions/gradle-8.14-wrapper.jar.sha256`): cùng giá trị. Tức là jar nguyên vẹn, là wrapper của Gradle 8.14. `apps/staff-mobile/gradle/wrapper/gradle-wrapper.properties:3` lại yêu cầu bản phân phối `gradle-9.9.0-bin.zip`, mà wrapper công bố của 9.9.0 là `621008afc4f5d59357fcf06ffa644dd5aade5e091bdc363742710445f73cdaf8` (cũng đọc trực tiếp): hai phiên bản khác nhau, chưa được thống nhất (`THIRD_PARTY_NOTICES.md` mục 2). CI giữ nó nguyên: `ci.yml:373-375`.
- Phông: các bản `woff2` ở `site/assets/fonts` và `apps/web/src/app/fonts` được chuyển từ TTF hoặc lấy từ gói `@fontsource` (`THIRD_PARTY_NOTICES.md:20`); OFL-1.1 cho phép nhưng người viết chưa so glyph từng tệp với upstream.
- Tệp khuôn Flutter (37 tệp, theo `docs/olp-2026/license-compliance.md:90`): 25 tệp trùng từng byte với khuôn tại commit `cc0734ac716fbb8b90f3f9db8020958b1553afa7` (ghi ở `apps/hub-mobile/.metadata`); 2 tệp chỉ khác ở dấu xuống dòng cuối hoặc ở khối điều kiện của khuôn đã được công cụ giải; 9 tệp khác khuôn vì dự án điền giá trị hoặc thêm dòng; `.metadata` không so được. Các biểu tượng PNG không bao giờ được so với khuôn. Đó là sửa của dự án trên tệp sinh ra từ khuôn, đã khai báo hai chủ bản quyền; không phải sửa một thư viện đính kèm.
- Không có bản sao sửa đổi của thư viện npm, Go hay Python trong cây (lệnh ở 5.1 ra 0).

### Tiêu chí 6. Tài liệu và giao tiếp (10 điểm)

**6.1 PASS.** GitHub Issues là bug tracker và đang được dùng.
- Lệnh (không đăng nhập, GitHub Search API): `repo:maiychrus25/OpenCoop-DX-OS is:issue is:open` = 21; `is:issue is:closed` = 46 (tổng 67 issue); issue đầu tiên `#1` tạo 2026-11-08T13:51:37Z, đã đóng.
  `has_issues: True` (mục 1.2).
- Bằng chứng trong cây: `.github/ISSUE_TEMPLATE/bug_report.yml` (mẫu báo lỗi song ngữ), `feature_request.yml`, `config.yml` (`blank_issues_enabled: false`, liên kết báo lỗ hổng bảo mật); `CONTRIBUTING.md:57-60` (mục "Báo lỗi và lỗ hổng"); `README.en.md:188`; `SECURITY.md:15-23` (báo lỗ hổng qua Private vulnerability reporting).
- Những điều một giám khảo sẽ thấy (đếm bằng Python chuẩn đọc `.../issues?state=all&per_page=100`, không đăng nhập, bỏ các mục có khoá `pull_request`): tổng 67 issue; 21 issue được tạo trong 57 giây (từ `2026-11-08T13:51:37Z` đến `13:52:34Z`), tức một lần nhập backlog ban đầu; 13 issue mang nhãn `bug`; 7 issue do tài khoản khác mở (6 của một thành viên đội, 1 của một tài khoản bên ngoài), 60 của chủ kho.
- Người viết không tạo issue nào.
- Giới hạn: số issue đếm lúc chạy lệnh; PR trong Search API không tính vào con số issue.

**6.2 PASS.** Có nhật ký thay đổi theo Keep a Changelog.
- Bằng chứng: `CHANGELOG.md:1-6` (định dạng Keep a Changelog 1.1.0, SemVer); `:8` `## [Unreleased]`; `:10` `## [2.0.0] - 2026-12-06` (thẻ `v2.0.0`); `:94` `## [1.46.0] - 2026-12-03`; cuối tệp `## [0.0.0] - 2026-07-09`; tổng 62 mục phiên bản (kể cả `[Unreleased]`).
  `scripts/release-notes.sh` buộc mỗi phát hành có mục tương ứng (`release.yml` bước "Check tag against package.json and CHANGELOG.md").
- Lệnh: `grep -c -E "^## \[" CHANGELOG.md` ra `62`.

**6.3 PASS.** Có README và hướng dẫn.
- Bằng chứng: `README.md` (tiếng Việt, mục "Bắt đầu nhanh" dòng 165), `docs/upgrading.md` (triển khai, nâng cấp, lùi bản), `README.en.md` (tiếng Anh), `docs/dev-setup.md` (cài đặt), `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `docs/README.md` (mục lục), `docs/adr/` (8 ADR).
- Lệnh: `python3 scripts/check-doc-links.py` ra `check-doc-links: 0 broken link(s)` (CI: `ci.yml:372`). Mốc "trước": cùng kiểm tra trên `c2e5f1156` ra `CONTRIBUTING.md:20: ./docs/DESIGN.md` và `check-doc-links: 1 broken link(s)`.
- README ghi `git checkout v2.0.0` (`README.md:174`), `make demo-up OPENTEA_VERSION=2.0.0` (`:178`) và `export OPENTEA_VERSION=2.0.0` (`:192`); thẻ `v2.0.0` và các ảnh GHCR `2.0.0` có thật: lượt Release Acceptance `47670797469` kéo mười ảnh `2.0.0` đã phát hành rồi chạy stack (4.5). Người viết không chạy các lệnh đó.

- Giới hạn: `docs/judging-guide.md` và kịch bản demo đã bị gỡ khỏi cây ứng viên khi gộp `main` (chủ dự án chủ ý bỏ tài liệu chấm khỏi trang giới thiệu); tài liệu này nằm trong `docs/olp-2026/` và không được README liên kết.

## 3. Bảng điểm trước và sau

Cột "Trước" ghi các điểm trừ mà một giám khảo có thể áp dụng ở `c2e5f1156`, kèm bằng chứng `đường-dẫn:dòng` ở mốc đó; đó là đọc của người viết, không phải điểm ban tổ chức đã chấm. Không tính con số đẹp: điều kiện mà việc áp dụng tuỳ cách đọc ghi rõ như vậy.

| Tiêu chí (tối đa) | Trước (`c2e5f1156`) | Sau (cây hiện tại) |
|-------------------|---------------------|-----------------------------|
| 1. Kho mã nguồn (5) | Không đo được từ cây mã: trạng thái công khai của kho không nằm trong cây | Công khai, `HTTP/2 200`, `private: False` (mục 2, 1.1-1.2). Phải kiểm lại ngày chấm |
| 2. Giấy phép OSI (10) | 2.1: kiểm tra của làn A chạy trên cây `c2e5f1156` (cách làm ở mục 2, 2.1) cho 630 tệp nguồn không có `SPDX-License-Identifier`: 580 chỉ có hai dòng văn xuôi (ví dụ `apps/web/src/app/layout.tsx:1-2`, `scripts/validate-env.sh:2-3`, `database/schema.sql`), 50 không có dòng nào; giám khảo đọc văn xuôi là đủ thì có thể không trừ. 2.2: n8n (không OSI) khởi động mặc định (`docker/docker-compose.yml:264`, không có `profiles`): đó là câu hỏi về tiền đề "lõi OSI" của cuộc thi, không phải về điều kiện 2.2. 2.3, 2.4 đạt ở mốc đó (`LICENSE:1`, `README.md:556`); `LICENSES/` có 4 tệp, thiếu `BSD-3-Clause.txt` | 2.1: `license-header-check.py` `OK` (5139 tệp theo dõi), 17 `.license`, 26 tệp trong danh sách cho phép; nhãn `REUSE.toml` vẫn là nhãn mặc định cho ảnh, phông, dữ liệu. 2.2: n8n ở profile `workflow` (`docker-compose.yml:268`, ADR 0008); 50 ảnh của dự án theo xác nhận của chủ bản quyền ngày 2026-12-06; `PASS`. `LICENSES/` có 5 tệp; `reuse lint` 5107/5107 |
| 3. Phát hành (5) | Đã có 50 bản phát hành `.tar.gz` + `SHA256SUMS` (`v1.2.0` đến `v1.46.0`) trước hạn nộp. Điểm trừ có thể: liên kết zip tự thêm của GitHub (3.3) | Như cũ cho các bản đã phát hành; không dự án nào tắt được liên kết zip. Bản 2.0.0 (thẻ `v2.0.0`, 2026-12-06T15:56:19Z) có bốn tệp: hai tệp `.tar.gz`, `SHA256SUMS`, `source.spdx.json`; `shasum -a 256 -c SHA256SUMS` ra `OK` cho cả ba tệp có tổng kiểm |
| 4. Dựng từ mã nguồn (10) | Không điều kiện nào của tiêu chí 4, 5, 6 bị trừ theo cách đọc chặt ở mốc này; các thay đổi tăng chất lượng bằng chứng. Ghi nhận ở mốc: Quick Start dùng `cd apps/web && npm run seed` (cần Node trên máy) | 4.1-4.3 đạt (mục 2). 4.4 đạt cho lõi; ngoại lệ Xcode/iOS, Windows/WPF, Android SDK. 4.5 `PASS`: Core và web chạy từ gói triển khai tải về, ngoài mọi bản checkout (lượt `47670797469`); giới hạn: `./dxos` và `dxos-cli` cần bản checkout |
| 5. Thư viện và gói đính kèm (10) | Như trên: không điều kiện nào bị trừ theo cách đọc chặt. Ghi nhận ở mốc: không có `THIRD_PARTY_NOTICES.md`; `check-dependencies-doc.py` chạy trên cây `c2e5f1156` báo 9 phụ thuộc trực tiếp thiếu (`@types/*` x7, `coverlet.collector`, `rsc.io/qr`); jar Gradle wrapper không được đối chiếu checksum | `THIRD_PARTY_NOTICES.md` (9 mục); `check-dependencies-doc.py` `OK` (52 tệp khai báo); `ci.yml:375` đối chiếu jar (wrapper 8.14, properties yêu cầu 9.9.0) |
| 6. Tài liệu (10) | Như trên: không điều kiện nào bị trừ. Ghi nhận ở mốc: một liên kết hỏng `CONTRIBUTING.md:20` (`./docs/DESIGN.md`); thương hiệu cũ trong nhiều tệp; `SECURITY.md` nêu TOTP bắt buộc không đúng với 1.46.0 (làn D) | `check-doc-links.py` 0 liên kết hỏng; README, README.en, dev-setup, `docs/upgrading.md`, CONTRIBUTING, SECURITY cập nhật; vẫn còn tên "OpenTea DX-OS" ở các tài liệu lịch sử |

Tổng: 21 trong 21 điều kiện có trạng thái `PASS` với bằng chứng người viết đã chạy hoặc nhìn thấy ngày 2026-12-06; không điều kiện nào `FAIL` hay `UNVERIFIED`. Các dòng mang giới hạn đã nêu trong ô trạng thái và trong mục 2: 1.1 và 1.2 (chỉ đúng tại lúc đo, lặp lại ngày chấm), 2.1 (kiểm tra chỉ chứng minh có dòng khai báo, không chứng minh dòng đó đúng), 2.2 (đọc, không có công cụ; 50 ảnh theo xác nhận của chủ dự án; logo Flutter, dữ liệu tham chiếu), 3.3 (liên kết zip tự thêm của GitHub; `.keras` của `models-2026.11`), 4.1 (chưa dựng từ mã nguồn trên máy sạch), 4.4 (Xcode, Windows/WPF, Android SDK; ba ứng dụng không có job CI), 4.5 (`./dxos` và `dxos-cli` cần bản checkout), 5.1, 5.2, 5.3. Không có phép cộng điểm: ban tổ chức không công bố trọng số từng dòng ngoài mức "điểm trừ" ở mục 1; việc ban tổ chức đọc các điều kiện đó ra sao do họ quyết định.

## 4. Rủi ro và ngoại lệ chưa giải quyết

**1.x, cần kiểm từ bên ngoài.** Việc kho công khai và có web viewer chỉ thấy được khi không đăng nhập. Lệnh: `curl -sI https://github.com/maiychrus25/OpenCoop-DX-OS | head -1` và đọc `https://api.github.com/repos/maiychrus25/OpenCoop-DX-OS` trường `private`. Kết quả quan sát 2026-12-06 (16:07 UTC): `HTTP/2 200`, `private: false`. Chạy lại ngày 2026-12-07 là việc của người đọc.

**2.1, kiểm tra chứng minh gì và không chứng minh gì.** `license-header-check.py` chứng minh mỗi tệp có đuôi nguồn có một dòng khai báo giấy phép (trong tệp, ở `.license`, hoặc trong danh sách cho phép). Nó không chứng minh dòng đó đúng. Danh sách cho phép (`scripts/license-header-allowlist.txt`) gồm hai lớp: `third-party` (24 tệp khuôn Flutter và Gradle wrapper, chủ bản quyền thật là upstream) và `generated` (2 tệp do công cụ ghi). Có 17 tệp `.license` (liệt kê ở mục 2, điều kiện 2.1). Các tệp không có dòng SPDX trong tệp (493 tệp, phân loại ở mục 2, 2.1) chỉ nằm dưới nhãn mặc định của `REUSE.toml`; `reuse lint` coi như đạt, nhưng với logo Flutter, ảnh sản phẩm sinh bằng công cụ tạo ảnh, banner, GIF và ảnh chụp, nhãn đó chỉ là nhãn mặc định, không phải bằng chứng nguồn. Tệp `.license` cho migration Prisma ghi chủ bản quyền theo tệp gốc; chưa kiểm hành vi Prisma khi thư mục migration có thêm tệp lạ (`prisma migrate deploy` cần PostgreSQL).

**2.2, ảnh, copyleft, n8n.**
- 50 ảnh minh hoạ và ảnh chụp của dự án (danh sách ở `THIRD_PARTY_NOTICES.md` mục 4, nhóm "Project-owned illustrations and photographs"; đếm: `git ls-files` với các mẫu đường dẫn của nhóm đó ra `50`): cơ sở là lời xác nhận của chủ dự án ngày 2026-12-06 (2.2) và khai báo MIT của `REUSE.toml`. Phần ngoài lời xác nhận giữ giới hạn: logo Flutter của tệp khuôn là nhãn của bên thứ ba; dữ liệu tham chiếu biên soạn từ nguồn công khai, không có giấy phép của nguồn ghi lại; các tệp banner README, banner và GIF sơ đồ do chủ dự án cung cấp hoặc do dự án vẽ (`docs/timelines/2026-12-06.md` "[17:07]" và PR 335, theo `THIRD_PARTY_NOTICES.md` mục 4). Nếu một ảnh ngoài lời xác nhận là của người khác thì là vấn đề giấy phép.
- Thành phần copyleft chạy như dịch vụ hoặc chương trình riêng: PostGIS, ClamAV, poppler-utils, psycopg (LGPL, liên kết động, không sửa), git (chỉ trong ảnh `dxos-builder` tuỳ chọn), fsfe/reuse-action (CI). Giải thích ở `docs/olp-2026/license-compliance.md` mục 5. Mosquitto là EPL-2.0 (`DEPENDENCIES.md:140`) và JUnit 4 (phụ thuộc kiểm thử của `apps/staff-mobile`) là EPL-1.0 (`DEPENDENCIES.md:395`), không phải GPL. Cách dùng đó không buộc mã của dự án phải theo giấy phép của chúng; đây là đọc của người viết, không phải ý kiến pháp lý.
- n8n (Sustainable Use License, không OSI) tuỳ chọn và tắt mặc định (`docker/docker-compose.yml:266-268`, ADR 0008). Một công cụ lập trình độc quyền (`DEPENDENCIES.md:348`) chỉ vào ảnh `dxos-builder` khi người dựng đặt `DXOS_BUILDER_TOOLS` (`platform/builder/Dockerfile:14-15`). Các dịch vụ LLM bên ngoài (ADR 0004) tắt khi `DXOS_EXTERNAL_LLM` rỗng (`.env.example`).
- Mattermost Team Edition (`mattermost/mattermost-team-edition:12.1.0`) nằm ở `docker/docker-compose.yml` (tìm `mattermost-team-edition`), `DEPENDENCIES.md:147` ghi MIT; người viết không đọc lại giấy phép upstream (UNVERIFIED).

**3.3, định dạng phát hành.** Tệp do dự án đính kèm: `.tar.gz`, `SHA256SUMS` và (từ `v2.0.0`) `source.spdx.json`. GitHub luôn thêm liên kết "Source code (zip)" và "Source code (tar.gz)"; không tắt được. Các bản đến `v1.46.0` (50 bản sản phẩm) chỉ có `opentea-dx-os-<phiên bản>.tar.gz` và `SHA256SUMS`; lệnh:
`gh release view v1.46.0 --repo maiychrus25/OpenCoop-DX-OS --json assets --jq '.assets[].name'`.

**4.2 và 4.3, cấu hình.** Cấu hình bằng hai tệp môi trường sao từ mẫu (`.env.example`, `docker/.env.local.example`) và biến của Make (`OPENTEA_VERSION`, `OPENTEA_IMAGE_PREFIX`, `COMPOSE_PROJECT_NAME`, `DEMO_PASSWORD`, `DXOS_BUILDER_TOOLS`), không sửa tiêu đề mã. Người dựng đặt các biến bí mật ở 4.3 trước khi chạy; mẫu để giá trị giả, và compose của bản phát hành từ chối khởi động khi thiếu năm biến nêu ở 4.3.

**4.4, công cụ dựng.** Bảng ở 4.4. Phần cần nền tảng không mở: iOS cần Xcode (không có CI dựng `apps/hub-mobile`); WPF cần Windows (`apps/staff-desktop` có job `windows-latest`, `apps/tea-iot` không có job); Android của `apps/staff-mobile` và `apps/hub-mobile` cần Android SDK (điều khoản của Google, không phải giấy phép OSI); `apps/staff-mobile` (Gradle) không có job dựng. Chưa dựng được các ứng dụng này không ảnh hưởng đường "Bắt đầu nhanh" (lõi, web, plugin), nhưng một giám khảo thử dựng chúng sẽ cần các nền tảng nói trên. Trên đường khởi động `make platform-up` có công cụ riêng của dự án (`dxos-cli gateway-sync`, MIT, chạy trong container, không biên dịch).

**4.5, chạy ngoài thư mục mã nguồn.** Xem 4.5: lượt `47670797469` chạy Core và web từ gói triển khai tải về, ngoài mọi bản checkout; giới hạn đã biết của `dxos-cli` và `./dxos` (gói triển khai không có `dxos`, `Makefile`, `miniapps/`; `platform/tests/test_core_without_n8n.py:62-71`). Giới hạn đã biết của lượt nâng cấp: job `upgrade-rehearsal` của Release Acceptance đi từ 1.45.0 (checkout thẻ `v1.45.0`) lên ứng viên rồi lùi; lượt `47660792272` diễn tập 1.45.0 lên `0a0cef4d2…` (2.0.0) và lùi, job `success`. Việc nâng cấp trực tiếp từ 1.46.0 lên 2.0.0 (`docs/upgrading.md`, mục "Từ 1.46.x lên 2.0.0") chưa được diễn tập.

**5.1, 5.2, 5.3, gói đính kèm.** Liệt kê ở 5.2. Gradle wrapper: jar 8.14 nguyên vẹn nhưng properties nói 9.9.0; chưa có quyết định thay jar (`THIRD_PARTY_NOTICES.md` mục 2). Ảnh khuôn Flutter (biểu tượng ứng dụng) vẫn là logo Flutter (`THIRD_PARTY_NOTICES.md:47`, mục mở). `docker/keycloak/themes/agrimarket/login/resources/css/styles.css:9` có `@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro...')`: trang đăng nhập Keycloak tải phông từ Google lúc chạy (một lần tải bên ngoài, không đính kèm tệp nào); bản phông OFL cũng nằm sẵn trong `docker/keycloak/themes/agrimarket/login/resources/fonts`. Phụ thuộc Docker: ảnh cố định theo thẻ, không theo digest. `npm install` còn ở `apps/web/Dockerfile:10` và ở `.github/workflows/release-acceptance.yml:264` (làn C không đổi hai chỗ này, có lý do ghi trong `CHANGELOG.md`).

**6.1.** GitHub Issues là bug tracker. Lệnh đếm (không đăng nhập, `search/issues`): xem 6.1 (21 mở, 46 đóng). Người viết không tạo issue.

**6.2 và 6.3.** `CHANGELOG.md`: mục đầu `[0.0.0] - 2026-07-09`, mục mới nhất `[2.0.0] - 2026-12-06`, mục `[Unreleased]` ở `CHANGELOG.md:8` để trống; `[2.0.0] - 2026-12-06` ở `CHANGELOG.md:10` chứa các thay đổi của đợt làm cứng và phát hành 2.0.0 (đã có thẻ `v2.0.0`). Danh sách tài liệu ở 6.3. Còn tên "OpenTea DX-OS" ở các tài liệu lịch sử (`docs/project-context.md`, `business-analysis.md`, `product-roadmap.md`, `database-schema.md`, `api-contract.md`, `rules-and-limits.md`, `testing-strategy.md`, `DESIGN.md`, ADR 0003/0004 theo báo cáo làn D) và nhiều định danh chạy còn tên cũ (`opentea-*` container, `agrimarket` realm, `OPENTEA_VERSION`, tệp nén của các bản trước 2.0.0 `opentea-dx-os-<phiên bản>.tar.gz`, thư mục nâng cấp cũ `opentea-dx-os-<số phiên bản>` trong `docs/upgrading.md`): đây là tên kỹ thuật cũ, không phải lỗi giấy phép, nhưng giám khảo sẽ thấy hai tên.

**Lịch sử Git (sự việc giám khảo có thể hỏi).** Ngày 2026-12-06, lịch sử của `main` bị viết lại để gỡ một dòng đồng tác giả tự động khỏi thông điệp của năm commit và 481 commit đứng sau chúng. Nội dung tệp, tác giả, người commit, ngày không đổi; chỉ mã cha đổi, nên mọi mã commit sau 2026-12-04 13:05 trong các tài liệu cũ là mã của lịch sử cũ. Một kịch bản độc lập so hai lịch sử: 4481 commit ở cả hai, đúng năm commit khác và mỗi commit khác đúng một dòng, cây mã ở đầu nhánh bằng nhau. Bốn chữ ký của các commit gộp do GitHub tạo mất theo. `main` được thay lúc 15:36, `integrate/wave6` lúc khoảng 15:45 (chủ dự án thay). Nguồn: ruling 113 trong `docs/masterplan/wave6/TechLead-rulings-2026-12-04.md:158`. Thẻ `v1.46.0` (commit `87f5e9eeadd32ece8a2551481846a29e71cb85e9`, ngày 2026-12-03) nằm trước mốc đó nên không đổi.
Lần viết lại thứ hai (phán quyết 114 trong `docs/masterplan/wave6/TechLead-rulings-2026-12-04.md`, lúc 19:02 ngày 2026-12-06 theo giờ ghi ở đó, theo lệnh của chủ dự án): sáu commit còn dòng đồng tác giả tự động được gỡ dòng đó, trên mọi nhánh và thẻ; nội dung tệp, tác giả và ngày giờ giữ nguyên. Thẻ `v2.0.0` và mọi mã commit trong tài liệu này (`0a0cef4d2…`) là mã sau lần viết lại đó (`git rev-parse v2.0.0^{commit}` ra `0a0cef4d239beb02eb229abd7f77bed1fa494edd`).
Trạng thái cũ lúc kiểm trước lần viết lại thứ hai (`origin/main` = `2e5b012ee`): lệnh `git log origin/main -i --grep='co-authored-by' --format=%h | wc -l` ra `6`. Cả sáu là dòng đồng tác giả tự động của hai tài khoản bot (4 dòng của một bot lập trình, 2 dòng của công cụ tự sửa lỗi trong pull request); không có dòng đồng tác giả của thành viên đội nào khác (đếm tên bằng `git log origin/main -i -E --grep='co-authored-by' --format=%b | grep -i 'co-authored-by' | sed 's/<.*//' | sort | uniq -c`). Đo lại ngày 2026-12-06 trên `origin/main` = `0a0cef4d2…`: `git log origin/main -i --grep='co-authored-by' --format=%h | wc -l` ra `0`. Nếu lịch sử bị viết lại lần nữa trước ngày chấm, mọi mã commit trong tài liệu này (kể cả `Commit được mô tả`) phải lấy lại từ lịch sử mới.


**Lỗi tìm thấy ngoài tệp này (đã sửa trong cùng nhánh, mỗi lỗi một commit nhỏ).** Số dòng lúc báo là của cây ứng viên `6769a3408`.
1. `docs/olp-2026/license-compliance.md:113-134`: số dòng `DEPENDENCIES.md` và `docker/docker-compose.yml` trôi; đã đối chiếu lại (PostGIS `:127`, ClamAV `:134`, poppler `:218`, git `:350`, reuse-action `:415`, Mosquitto `:140`, `:142`, `:145`, `:146`, `docker-compose.yml:397`) và tổng 5138 tệp.
2. `docker/docker-compose.yml:369`: dòng chú thích "MinIO is an S3-compatible object storage (AGPL-3.0, OSI-approved)" nằm trên dịch vụ SeaweedFS; đã xoá đúng dòng đó; `python -m pytest platform/tests -q` vẫn đạt.
3. `THIRD_PARTY_NOTICES.md` mục 4: số `210` sai; đã đếm lại ra `225`, thêm hai nhóm (banner/social preview 6 tệp, GIF vào "Drawn diagrams" 9 tệp) và đưa hai ảnh chụp mới vào "Captures"; `site/og-image.png` có cùng nội dung (cùng blob) với `docs/assets/social-preview.png`; thêm câu nói nhãn `REUSE.toml` là mặc định, không phải bằng chứng nguồn.
4. `DEPENDENCIES.md:1` và `:322`: tên thương hiệu cũ; đã đổi.
5. `ai-models/ATTRIBUTION.md:94`: chỉ nêu `download-model.ps1`; đã nêu thêm `download-model.sh`.
6. `THIRD_PARTY_NOTICES.md:14` ("pinned by a lock file" sai cho Python, NuGet, Gradle) và `:132` (SBOM "mọi bản phát hành"): đã sửa.
Lỗi 1 của báo cáo trước (README thiếu `--profile workflow`, thiếu liên kết `THIRD_PARTY_NOTICES.md` và dòng SBOM): đã kiểm trên cây sau khi gộp làn phát hành: `README.md:199` có `$COMPOSE --profile workflow stop web n8n`, `README.md:250` và `:318` liên kết `THIRD_PARTY_NOTICES.md`; không còn là lỗi (`README.md:251` liên kết `scripts/sbom.sh` với nhãn SBOM, `README.md:319` nhắc SBOM; `README.en.md:119` cũng có).


## 5. Việc còn chờ trước khi đề xuất 50/50

Không dòng nào của 21 điều kiện còn ở trạng thái chờ hoặc `UNVERIFIED`: mỗi dòng có lệnh và kết quả ở mục 2. Phần còn lại là việc lặp lại và các giới hạn thường trực.

| Việc | Cách làm |
|------|----------|
| 1.x vào ngày chấm (lặp lại phép đo, không phải bằng chứng còn thiếu) | Chạy lại `curl -sI https://github.com/maiychrus25/OpenCoop-DX-OS \| head -1` và `gh api repos/maiychrus25/OpenCoop-DX-OS --jq '.private'` ngày 2026-12-07; kho phải còn công khai |
| Lượt Release Acceptance `47670797469`: hai job khác (diễn tập nâng cấp, "Boot release stack and probe") | Còn đang chạy lúc người viết đọc lần cuối; kết luận 4.5 chỉ dựa vào job gói tải về (`success`). Đọc lại bằng `gh run view 47670797469 --repo maiychrus25/OpenCoop-DX-OS --json status,conclusion,jobs` |

Các giới hạn thường trực (không phải việc chờ, đã nêu ở mục 2 và 4):
- Nâng cấp trực tiếp từ 1.46.0 lên 2.0.0 chưa được diễn tập; 1.45.0 lên 2.0.0 và lùi đã được diễn tập (lượt `47660792272`).
- `./dxos` và `dxos-cli` cần bản checkout: mini-app không cài được từ gói triển khai giải nén (4.5).
- 4.4: iOS cần Xcode, WPF cần Windows, Android cần Android SDK; không job CI nào dựng `apps/hub-mobile`, `apps/staff-mobile`, `apps/tea-iot`.
- 2.2: đánh giá tương thích giấy phép là đọc; logo Flutter của tệp khuôn là nhãn của bên thứ ba; dữ liệu tham chiếu biên soạn từ nguồn công khai dưới nhãn mặc định.
- 3.3: GitHub tự thêm liên kết "Source code (zip)"; `.keras` của `models-2026.11` là vùng chứa zip.
- Điểm mở không thuộc 21 điều kiện nhưng có thể bị hỏi: chủ bản quyền "Vu Dinh Dat" ở ba ứng dụng; Gradle wrapper 8.14 so với 9.9.0 (`THIRD_PARTY_NOTICES.md` mục 2).
- Mattermost Team Edition: giấy phép upstream chưa đọc lại (`DEPENDENCIES.md:147` ghi MIT; mục 4, 2.2); không thuộc 21 điều kiện.
- Tên cũ "OpenTea DX-OS" còn ở tài liệu lịch sử và định danh chạy (mục 4, 6.2 và 6.3).

Mọi dòng của 21 điều kiện đã có bằng chứng thực tế nêu ở mục 2, và `Commit được mô tả` ở đầu tài liệu đã điền. Đề xuất phê duyệt 50/50 là quyết định của chủ dự án; người viết ghi các giới hạn trên để quyết định đó dựa trên toàn bộ dữ liệu.

<!-- REUSE-IgnoreEnd -->

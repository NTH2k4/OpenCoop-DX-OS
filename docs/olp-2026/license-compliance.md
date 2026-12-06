<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

# Báo cáo tuân thủ giấy phép (WP01)

Giấy phép của dự án là MIT (`LICENSE:1`). Báo cáo này ghi lại hiện trạng của nhánh `pof/license-compliance`: mỗi tệp git theo dõi
đã được phân loại giấy phép chưa, tệp nguồn có tự khai báo giấy phép không, thành phần bên thứ ba nào nằm trong cây, thành phần
copyleft nào được dùng và cách dùng, mô hình AI và giọng đọc, phông chữ. Mỗi nhận định đi kèm `đường-dẫn:dòng` hoặc lệnh kiểm.

## 1. Cách kiểm và kết quả

| Kiểm tra | Lệnh | Kết quả sau khi sửa |
|----------|------|---------------------|
| REUSE 3.3 | `reuse lint` (reuse 6.3.0) | `Files with copyright information: 5082 / 5082`, `Files with license information: 5082 / 5082`, compliant |
| Tệp nguồn tự khai báo giấy phép | `python3 scripts/license-header-check.py --by-folder` | thoát 0, không vi phạm |
| Kiểm thử | `python -m pytest platform/tests -q` | 405 đạt (`platform/tests/test_license_header_check.py` thêm 5 ca) |

`reuse lint` đã đạt trước khi sửa vì `REUSE.toml:7-11` có chú thích phủ toàn bộ (`path = "**"`, MIT, `2026 OpenTea Developers`): mọi tệp
đều được "phân loại" mà không cần tự nói gì. Vì thế thêm kiểm tra thứ hai, `scripts/license-header-check.py`, **không** chấp nhận
chú thích `REUSE.toml` cho tệp nguồn. Một tệp nguồn đạt khi (a) có `SPDX-License-Identifier` trong 30 dòng đầu, hoặc (b) có tệp
`<tệp>.license` cùng thư mục, hoặc (c) khớp một dòng trong `scripts/license-header-allowlist.txt` (mỗi dòng: loại | mẫu đường dẫn | lý do).
Kiểm tra chạy ở bước "Licence header check" của job `REUSE & Secret Scan` (`.github/workflows/ci.yml`, ngay sau bước REUSE).

Danh sách đuôi tệp được coi là mã nguồn: `scripts/license-header-check.py` (hằng `SOURCE_EXTENSIONS`, `SOURCE_NAMES`): ts, tsx, js, mjs, cjs,
py, go, sh, ps1, bat, cs, kt, kts, java, dart, swift, h, m, sql, css, html, yml, yaml, xaml, prisma, Dockerfile, Makefile, `dxos`, `gradlew`.
JSON, markdown, ảnh, phông, tệp khoá, tệp `.csproj`/`.xml`/`.plist` và tệp nhị phân không bị kiểm tra theo cách này (chúng nằm dưới
`REUSE.toml`, xem mục 2, lớp c).

## 2. Phân loại tệp theo thư mục cấp cao nhất

Lớp: (a) có `SPDX-License-Identifier` ngay trong tệp; (b) nguồn có tệp `.license` đi kèm; (c) không nguồn, không có (a) hay (b), chỉ nằm
dưới chú thích `REUSE.toml` (cộng 1 tệp trong danh sách cho phép); (d) không có gì: 0 tệp, vì `REUSE.toml:7-11` phủ tất cả. Cột `.license`
là chính các tệp `.license` (17 tệp, đếm riêng).

| Thư mục | (a) trong tệp | (b) sidecar | (c) chỉ REUSE.toml | `.license` | Trước khi sửa: nguồn không tự khai báo |
|---------|--------------:|------------:|-------------------:|-----------:|---------------------------------------:|
| (gốc) | 9 | 0 | 11 | 0 | 0 |
| `.github` | 9 | 1 | 0 | 1 | 4 |
| `LICENSES` | 0 | 0 | 5 | 0 | 0 |
| `ai-models` | 8 | 0 | 9 | 0 | 1 |
| `apps` | 3064 | 12 | 256 | 12 | 569 |
| `database` | 2 | 0 | 0 | 0 | 2 |
| `docker` | 7 | 2 | 15 | 2 | 6 |
| `docs` | 257 | 0 | 111 | 0 | 10 |
| `miniapps` | 714 | 2 | 34 | 2 | 0 |
| `piper-voices` | 0 | 0 | 1 | 0 | 0 |
| `platform` | 464 | 0 | 48 | 0 | 0 |
| `scripts` | 30 | 0 | 0 | 0 | 10 |
| `site` | 6 | 0 | 11 | 0 | 0 |
| `workflows` | 0 | 0 | 9 | 0 | 0 |
| **Tổng** | **4570** | **17** | **510** | **17** | **602** |

(Tổng tệp theo dõi 5114 = 4570 + 17 + 510 + 17. Lớp (c) của `apps` gồm `apps/web/next-env.d.ts`, tệp Next.js tự ghi lại, nằm trong danh sách cho phép với
loại `generated`: `scripts/license-header-allowlist.txt:7`.) Số liệu lấy từ lần chạy cuối của `python3 scripts/license-header-check.py --by-folder`.
Trước khi sửa: 602 tệp nguồn không tự khai báo. 575 chỉ có dòng văn xuôi `Copyright (c) 2026 OpenTea Developers / Licensed under the MIT License`
(không phải mã định danh SPDX) và được viết lại; 11 không có gì và được thêm tiêu đề; 16 được xử lý bằng tệp `.license` hoặc danh sách cho phép (mục 3).

## 3. Những gì đã sửa

| Nhóm | Số tệp | Cách sửa |
|------|-------:|----------|
| Dòng văn xuôi `Copyright (c)...Licensed under the MIT License` | 575 | Viết lại thành hai dòng SPDX (`SPDX-License-Identifier: MIT`, `SPDX-FileCopyrightText: 2026 OpenTea Developers`), cùng kiểu chú thích, cùng chỗ |
| Không có tiêu đề (docs prototype, mã tham chiếu, `scripts/*.ps1`, `build.py`) | 11 | Thêm hai dòng SPDX đúng kiểu chú thích; `docs/masterplan/uiux-v1.0/prototype/index.html` dựng lại từ khuôn bằng `build.py` |
| 11 tệp `migration.sql` đã áp dụng | 11 | Tệp `.license` đi kèm, giữ nguyên byte (Prisma tính checksum từng migration) |
| `.github/workflows/ci.yml`, `docker/docker-compose.yml`, `docker/docker-compose.release.yml` | 3 | Tệp `.license` đi kèm, giữ nguyên byte (các nhánh khác đang sửa ba tệp này) |
| `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` | 1 | Tệp `.license`: `BSD-3-Clause`, `2014 The Flutter Authors`; thêm `LICENSES/BSD-3-Clause.txt` (`reuse download BSD-3-Clause`) |
| `apps/web/next-env.d.ts` | 1 | Danh sách cho phép, loại `generated` |
| `REUSE.toml:39` | 1 | Năm bản quyền của phông Be Vietnam Pro đổi từ 2019 sang 2021 cho khớp `OFL.txt` đi kèm (mục 6) |

Tệp `.bak`/`-v2` không được tạo. Tệp tiêu đề cũ ở 3 tệp sidecar-hoá (`ci.yml`, hai tệp compose) vẫn giữ dòng văn xuôi cũ cạnh `.license`.

## 4. Tệp của bên thứ ba nằm trong cây

| Tệp | Chủ bản quyền | Giấy phép | Nguồn / bằng chứng |
|-----|---------------|-----------|--------------------|
| `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` | The Flutter Authors (2014) | BSD-3-Clause | Nội dung (một dòng `#import "GeneratedPluginRegistrant.h"`) trùng từng byte với `packages/flutter_tools/templates/app/ios.tmpl/Runner/Runner-Bridging-Header.h` của Flutter tại commit `cc0734ac716fbb8b90f3f9db8020958b1553afa7`, đúng commit ghi ở `apps/hub-mobile/.metadata:8`; ID `74858FAD1ED2DC5600515810` ở `apps/hub-mobile/ios/Runner.xcodeproj/project.pbxproj:49` là ID của khuôn; `LICENSE` của Flutter cùng commit mở đầu bằng `Copyright 2014 The Flutter Authors. All rights reserved.` (BSD-3-Clause) |
| `apps/staff-mobile/gradlew`, `apps/staff-mobile/gradlew.bat` | the original authors (Gradle) | Apache-2.0 | `apps/staff-mobile/gradlew:4,18`, `apps/staff-mobile/gradlew.bat:16` |
| `apps/staff-mobile/gradle/wrapper/gradle-wrapper.jar`, `.properties` | the original authors (Gradle), 2015-2021 | Apache-2.0 | `REUSE.toml:43-47` |
| Be Vietnam Pro (4 thư mục, mục 6) | The Be Vietnam Pro Project Authors, 2021 | OFL-1.1 | `REUSE.toml:36-40` |
| `piper-voices/vi_VN-vais1000-medium.onnx.json` | Rhasspy contributors; tác giả kho VAIS-1000 | CC-BY-4.0 | `REUSE.toml:29-33`; thẻ mô hình của rhasspy/piper-voices ghi `License: https://creativecommons.org/licenses/by/4.0/` |
| `ai-models/class_names.txt` | CuongKenn và ICTU-OpenAgri Contributors | MIT | `REUSE.toml:22-26`, `ai-models/ATTRIBUTION.md:19-23`; `LICENSE` của kho gốc ghi `Copyright (c) 2025 CuongKenn and ICTU-OpenAgri Contributors` |
| `platform/demo/reference/*/weather.csv` (3 tệp) | Open-Meteo.com | CC-BY-4.0 | `REUSE.toml:51-55`; ghi công trong `SOURCES.md` từng thư mục |
| `apps/staff-desktop`, `apps/staff-mobile`, `apps/tea-iot` (tệp có `SPDX-FileCopyrightText: 2026 Vu Dinh Dat`) | Vu Dinh Dat | MIT | `apps/*/LICENSE:3`; tiêu đề trong tệp, ví dụ `apps/staff-desktop/src/TeaStaff.Core/Domain/Enums.cs:2`. Khác chủ bản quyền với `LICENSE` gốc (`OpenTea Developers`) nhưng cùng MIT |

Mã định danh SPDX duy nhất xuất hiện trong tiêu đề tệp ngoài `MIT` là `Apache-2.0` ở hai tệp `gradlew`/`gradlew.bat` (quét tay bằng một đoạn Python đọc 3000 byte đầu mỗi tệp theo dõi).

## 5. Copyleft

Kiểm tra: không có tệp GPL/LGPL/AGPL nào nằm trong cây. Lệnh: `grep -rIl -e "GNU General Public License" -e "GNU Lesser General" -e "GPL-" -e "AGPL" .`
chỉ trả về tài liệu (README, `DEPENDENCIES.md`, `docs/`), `docker/docker-compose.yml` (một dòng chú thích), `platform/cli/dxos_cli/manifest.py`
(danh sách mã giấy phép) và `platform/builder/allowed-requirements.txt` (một chú thích). Không có tệp văn bản giấy phép GPL, và `LICENSES/` chỉ có
Apache-2.0, BSD-3-Clause, CC-BY-4.0, MIT, OFL-1.1.

Thành phần copyleft dự án dùng (theo `DEPENDENCIES.md`), tất cả chạy như chương trình riêng hoặc thư viện liên kết động chưa sửa, không sao chép mã vào cây:

| Thành phần | Giấy phép | Cách dùng | Bằng chứng |
|------------|-----------|-----------|------------|
| PostGIS 3.7.0 | GPL-2.0-or-later | Gói `postgresql-16-postgis-3` cài trong image PostgreSQL, chạy như một phần của máy chủ cơ sở dữ liệu | `DEPENDENCIES.md:108`, `platform/postgres/Dockerfile:5` |
| ClamAV 1.4.6 | GPL-2.0 | Image `clamav/clamav-debian:1.4.6`, dịch vụ mạng riêng, không liên kết | `DEPENDENCIES.md:115`, `docker/docker-compose.yml:395` |
| poppler-utils | GPL-2.0 hoặc GPL-3.0 | `pdftotext`/`pdftoppm` gọi như chương trình riêng trong image `miniapps/ocop-dossier` | `DEPENDENCIES.md:196`, `miniapps/ocop-dossier/Dockerfile` |
| psycopg[binary] 3.3.6 | LGPL-3.0 | Thư viện Python liên kết động, không sửa, trong `dxos-cli`, `dxos-dataops`, `dxos-scanner` và các mini-app | `platform/cli/requirements.txt:6`, `platform/dataops/requirements.txt:7`, `platform/scanner/requirements.txt:5`, `DEPENDENCIES.md:132` |
| fsfe/reuse-action v6.0.0 | GPL-3.0-or-later | Công cụ CI, không nằm trong sản phẩm | `DEPENDENCIES.md:375`, `.github/workflows/ci.yml:380` |

Mosquitto (`eclipse-mosquitto:2.1.2-alpine`) là EPL-2.0 (`DEPENDENCIES.md:118`), không phải GPL; chạy như dịch vụ mạng riêng. Dòng chú thích
`docker/docker-compose.yml:366` ("MinIO ... AGPL-3.0") đã cũ: dịch vụ ngay dưới đó là SeaweedFS (Apache-2.0); MinIO không còn trong compose (chú thích thuộc tệp
của nhánh khác, chưa sửa).

## 6. Mô hình AI và giọng đọc

| Tệp | Trong git? | Lấy từ đâu | Giấy phép và nguồn theo kho |
|-----|-----------|------------|------------------------------|
| `ai-models/leaf_disease_model.keras` | Không | `download-model.sh` (`BASE_URL`, dòng 14) tải từ bản phát hành `models-2026.11`, kiểm SHA-256 ở `models.sha256:1` | MIT, CuongKenn/ICTU-OpenAgri (`ai-models/ATTRIBUTION.md:5-13`, `REUSE.toml:22-26`) |
| `ai-models/class_names.txt` | Có | Sao từ ICTU-OpenAgri | MIT (như trên) |
| `ai-models/tea_leaf_model.keras` | Không | `download-model.sh`, `models.sha256:2` | MIT, OpenTea; trọng số dẫn xuất từ ba tập dữ liệu CC BY 4.0 (Kimutai và Förster; Islam; Billah và cộng sự) và trọng số ImageNet MobileNetV2 (Apache-2.0): `ai-models/ATTRIBUTION.md:28-57` |
| `ai-models/tea_class_names.txt`, `tea_class_names_vi.json`, `ai-models/tea/*` | Có | Do dự án viết | MIT (`ai-models/ATTRIBUTION.md:34`); không có ảnh huấn luyện trong kho (`ai-models/ATTRIBUTION.md:49`) |
| `piper-voices/vi_VN-vais1000-medium.onnx` | Không (chỉ `.onnx.json` có trong git) | `download-model.sh`, `models.sha256:3` | CC-BY-4.0, rhasspy/piper-voices, tập VAIS-1000 (`REUSE.toml:29-33`, `DEPENDENCIES.md:124`); thẻ mô hình ở upstream nêu giọng này tinh chỉnh từ mô hình nền `hifi_tts_92` (giấy phép của tập Hi-Fi TTS chưa kiểm, xem mục 8) |
| `qwen2.5:0.5b` | Không | `ollama-init` kéo về khi chạy | Apache-2.0 theo `DEPENDENCIES.md:120` (chưa kiểm ở upstream, mục 8) |
| `ggml-small.bin`, `ggml-base.bin`, `ggml-medium.bin` | Không | `stt-init` tải từ `ggerganov/whisper.cpp` ở commit cố định | MIT theo `DEPENDENCIES.md:123` (chưa kiểm ở upstream, mục 8) |

`download-model.sh` và `download-model.ps1:8` cùng trỏ tới `https://github.com/maiychrus25/OpenCoop-DX-OS/releases/download/models-2026.11`. Mỗi tệp tải về bị xoá và script thoát lỗi
nếu SHA-256 khác `models.sha256` (`download-model.sh:37-41`).

Phông chữ Be Vietnam Pro, OFL-1.1: bốn thư mục (`apps/hub-mobile/assets/fonts`, `apps/web/src/app/fonts`, `docker/keycloak/themes/agrimarket/login/resources/fonts`,
`site/assets/fonts`) đều có tệp giấy phép (`OFL.txt` hoặc `OFL-1.1.txt`) mở đầu bằng `Copyright 2021 The Be Vietnam Pro Project Authors (https://github.com/bettergui/BeVietnamPro)` và
câu `This Font Software is licensed under the SIL Open Font License, Version 1.1.` Dòng bản quyền này khớp `OFL.txt` ở upstream (`bettergui/BeVietnamPro`, nhánh main, kiểm ngày 2026-12-06).
Trước khi sửa, `REUSE.toml:39` ghi `2019`: sai so với các tệp OFL đi kèm, nay là `2021`. `LICENSES/OFL-1.1.txt` có mặt.

## 7. Phát hiện cần chủ dự án quyết định

1. **Tệp do `flutter create` sinh ra mang tiêu đề MIT của dự án.** `apps/hub-mobile/ios/RunnerTests/RunnerTests.swift` là bản khuôn của Flutter (so với
   `app/ios.tmpl/RunnerTests/RunnerTests.swift.tmpl`: chỉ khác phần điều kiện của khuôn), `AppDelegate.swift`, `SceneDelegate.swift`, `MainActivity.kt` cũng là mã khuôn rất ngắn; tất cả mang
   `SPDX-FileCopyrightText: 2026 OpenTea Developers`. Kho Flutter là BSD-3-Clause nhưng không thể xác lập từ kho này rằng mã sinh ra từ khuôn thuộc BSD-3-Clause hay thuộc người dùng,
   nên chỉ `Runner-Bridging-Header.h` (nguyên văn, không sửa) được chuyển sang BSD-3-Clause; các tệp còn lại giữ nguyên, chưa xác minh.
2. **Chủ bản quyền không đồng nhất.** `LICENSE:3` ghi `OpenTea Developers`; `apps/staff-desktop/LICENSE`, `apps/staff-mobile/LICENSE`, `apps/tea-iot/LICENSE` ghi `Vu Dinh Dat`,
   và 135 tệp mang `SPDX-FileCopyrightText: 2026 Vu Dinh Dat`. Cùng giấy phép MIT nên không mâu thuẫn, nhưng nên có một dòng trong `DEPENDENCIES.md` hoặc `README` nói rõ.
3. **`ai-models/ATTRIBUTION.md` còn câu cũ** "Model weights are git-ignored; download via `download-model.ps1` script" (`ai-models/ATTRIBUTION.md:94`); thực tế là `download-model.sh` hoặc `.ps1`,
   cả hai kiểm SHA-256. Tệp này thuộc phạm vi tài liệu, chưa sửa.

## 8. Chưa kiểm được

- Giấy phép upstream của `qwen2.5:0.5b`, ba mô hình ggml và tập Hi-Fi TTS (mô hình nền của giọng Piper): chỉ biết như `DEPENDENCIES.md` ghi, chưa đối chiếu nguồn gốc (cần mở trang mô hình của từng cái).
- Hành vi của Prisma khi thư mục migration có thêm tệp `.license`: Prisma chỉ đọc `migration.sql`, nhưng chưa chạy `prisma migrate deploy` ở đây (cần một PostgreSQL); các tệp `.license` ở cạnh `migration.sql`, không đổi byte của nó.
- Các bài kiểm thử Jest của `apps/web` và việc dựng Docker, Flutter, Gradle, .NET: không chạy (không có `node_modules` và không được dựng image trên máy này). Phần đổi chỉ là dòng chú thích ở đầu tệp; đã kiểm bằng
  `bash -n` cho các script shell, `py_compile` cho hai tệp Python, `reuse lint` và toàn bộ `platform/tests` (405 đạt) cùng `platform/cli/tests` (1316 đạt, 3 bỏ qua).
- Bước CI mới chưa chạy trên GitHub Actions (kho riêng tư/không có Actions); tương đương cục bộ là lệnh ở mục 1.
- Giấy phép của các gói npm/pip/go/nuget phụ thuộc, tổng kiểm Gradle wrapper, SBOM: thuộc nhánh khác.

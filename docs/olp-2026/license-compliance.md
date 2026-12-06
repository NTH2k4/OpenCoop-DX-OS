<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

<!-- REUSE-IgnoreStart -->

# Báo cáo tuân thủ giấy phép (WP01)

Giấy phép của dự án là MIT (`LICENSE:1`). Báo cáo này ghi lại hiện trạng của nhánh `pof/license-compliance`: mỗi tệp git theo dõi
đã được phân loại giấy phép chưa, tệp nguồn có tự khai báo giấy phép không, thành phần bên thứ ba nào nằm trong cây, thành phần
copyleft nào được dùng và cách dùng, mô hình AI và giọng đọc, phông chữ. Mỗi nhận định đi kèm `đường-dẫn:dòng` hoặc lệnh kiểm.

## 1. Cách kiểm và kết quả

| Kiểm tra | Lệnh | Kết quả sau khi sửa |
|----------|------|---------------------|
| REUSE 3.3 | `reuse lint` (reuse 6.3.0) | `Files with copyright information: 5082 / 5082`, `Files with license information: 5082 / 5082`, compliant |
| Tệp nguồn tự khai báo giấy phép | `python3 scripts/license-header-check.py --by-folder` | thoát 0, không vi phạm |
| Kiểm thử | `python -m pytest platform/tests -q` | 411 đạt (`platform/tests/test_license_header_check.py`: 11 ca) |

`reuse lint` đã đạt trước khi sửa vì `REUSE.toml:7-11` có chú thích phủ toàn bộ (`path = "**"`, MIT, `2026 OpenTea Developers`): mọi tệp
đều được "phân loại" mà không cần tự nói gì. Vì thế thêm kiểm tra thứ hai, `scripts/license-header-check.py`, **không** chấp nhận
chú thích `REUSE.toml` cho tệp nguồn. Một tệp nguồn đạt khi (a) có `SPDX-License-Identifier` trong 30 dòng đầu, hoặc (b) có tệp
`<tệp>.license` cùng thư mục, hoặc (c) khớp một dòng trong `scripts/license-header-allowlist.txt` (mỗi dòng: loại | mẫu đường dẫn | lý do).
Kiểm tra chạy ở bước "Licence header check" của job `REUSE & Secret Scan` (`.github/workflows/ci.yml`, ngay sau bước REUSE).

Danh sách đuôi tệp được coi là mã nguồn: `scripts/license-header-check.py` (hằng `SOURCE_EXTENSIONS`, `SOURCE_NAMES`): ts, tsx, jsx, js, mjs, cjs,
py, go, sh, bash, zsh, ps1, bat, cs, kt, kts, gradle, java, dart, swift, h, m, c, cpp, rs, rb, php, lua, tf, sql, graphql, css, scss, vue, html, ftl,
yml, yaml, xaml, prisma, Dockerfile, Containerfile, Makefile, `dxos`, `gradlew`; và các định dạng markup/cấu hình có thể mang chú thích: xml, plist,
xcconfig, properties, storyboard, pbxproj, xcscheme, xcworkspacedata, xcsettings, toml, csproj, props. JSON không có chú thích nên không tính là nguồn; markdown, ảnh,
phông, tệp khoá và tệp nhị phân cũng không (chúng nằm dưới `REUSE.toml`, xem mục 2, lớp c). Mỗi tệp thuộc các đuôi trên phải tự khai báo (trong tệp hoặc `.license`)
hoặc nằm trong danh sách cho phép kèm loại và lý do; kiểm tra từ chối mọi mẫu có ký tự đại diện ở đoạn đường dẫn đầu tiên (kể cả `*`, `**`, `*.ts`, `**.xml`) và mẫu khớp quá 100 tệp tracked. Một dòng
mã định danh SPDX để trống, hay một tệp `.license` rỗng, không được tính.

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
| `docker` | 10 | 2 | 12 | 2 | 6 |
| `docs` | 257 | 0 | 111 | 0 | 10 |
| `miniapps` | 714 | 2 | 34 | 2 | 0 |
| `piper-voices` | 0 | 0 | 1 | 0 | 0 |
| `platform` | 464 | 0 | 48 | 0 | 0 |
| `scripts` | 30 | 0 | 0 | 0 | 10 |
| `site` | 6 | 0 | 11 | 0 | 0 |
| `workflows` | 0 | 0 | 9 | 0 | 0 |
| **Tổng** | **4573** | **17** | **507** | **17** | **602** |

(Bảng theo thư mục là số liệu lúc viết, tổng 5114. Tổng tệp theo dõi hiện tại 5138 = 4585 (a) + 17 (b) + 519 (c: 493 tệp không phải nguồn và 26 tệp trong danh sách cho phép) + 17 tệp `.license`, theo `python3 scripts/license-header-check.py`. Lớp (c) của `apps` gồm 26 tệp trong danh sách cho phép: 24 loại `third-party` (tệp khuôn Flutter và Gradle wrapper, mục 4)
và 2 loại `generated` (`apps/web/next-env.d.ts`, `apps/web/prisma/migrations/migration_lock.toml`), xem `scripts/license-header-allowlist.txt`. Cột "Trước khi sửa" đếm theo
phiên bản đầu của kiểm tra, chưa tính các đuôi xml/plist/properties/toml thêm ở vòng sửa sau; với danh sách đuôi mới có thêm 28 tệp bị bắt: 23 tệp khuôn Flutter, `staff-mobile/.../gradle-wrapper.properties`, `migration_lock.toml` và 3 tệp `.properties` của giao diện Keycloak.) Số liệu lấy từ lần chạy cuối của `python3 scripts/license-header-check.py --by-folder`.
Trước khi sửa: 602 tệp nguồn không tự khai báo. 575 chỉ có dòng văn xuôi `Copyright (c) 2026 OpenTea Developers / Licensed under the MIT License`
(không phải mã định danh SPDX) và được viết lại; 11 không có gì và được thêm tiêu đề; 16 được xử lý bằng tệp `.license` hoặc danh sách cho phép (mục 3).

## 3. Những gì đã sửa

| Nhóm | Số tệp | Cách sửa |
|------|-------:|----------|
| Dòng văn xuôi `Copyright (c)...Licensed under the MIT License` | 575 | Viết lại thành hai dòng SPDX (`SPDX-License-Identifier: MIT`, `SPDX-FileCopyrightText: 2026 OpenTea Developers`), cùng kiểu chú thích, cùng chỗ |
| Không có tiêu đề (docs prototype, mã tham chiếu, `scripts/*.ps1`, `build.py`) | 11 | Thêm hai dòng SPDX đúng kiểu chú thích; `docs/masterplan/uiux-v1.0/prototype/index.html` dựng lại từ khuôn bằng `build.py` |
| 11 tệp `migration.sql` đã áp dụng | 11 | Tệp `.license` đi kèm, giữ nguyên byte (Prisma tính checksum từng migration). 10 tệp không tự nói gì về chủ bản quyền nên ghi `2026 OpenTea Developers` (như chú thích phủ toàn bộ vốn có); `20260828134608_fix_lots_schema_and_htx_backfill/migration.sql:3-4` ghi `Copyright (c) 2026 Nguyen Tran Anh Hoang`, nên tệp `.license` của nó ghi đúng `2026 Nguyen Tran Anh Hoang` |
| `.github/workflows/ci.yml`, `docker/docker-compose.yml`, `docker/docker-compose.release.yml` | 3 | Tệp `.license` đi kèm, giữ nguyên byte (các nhánh khác đang sửa ba tệp này) |
| `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` | 1 | Tệp `.license`: `BSD-3-Clause`, `2014 The Flutter Authors`; thêm `LICENSES/BSD-3-Clause.txt` (`reuse download BSD-3-Clause`) |
| `apps/web/next-env.d.ts` | 1 | Danh sách cho phép, loại `generated` |
| Tệp khuôn `flutter create` khác của `apps/hub-mobile` (mục 4) | 37 | 8 tệp có tiêu đề MIT/OpenTea cũ: đổi sang `BSD-3-Clause` và `2014 The Flutter Authors` (thêm `2026 OpenTea Developers` ở 4 tệp dự án đã sửa); 29 tệp không tiêu đề (trong đó `.metadata` chưa so được): hai chú thích `REUSE.toml` (`override`); 24 tệp thuộc đuôi nguồn nằm trong danh sách cho phép loại `third-party` |
| `apps/staff-desktop/src/TeaStaff.Desktop/AssemblyInfo.cs` | 1 | Khối `ThemeInfo` của khuôn WPF; chủ bản quyền đổi từ `OpenTea Developers` sang `.NET Foundation and Contributors`, giấy phép MIT (mục 4, chưa so với khuôn) |
| `docker/keycloak/themes/agrimarket/login/theme.properties`, `messages/messages_{en,vi}.properties` | 3 | Tệp của dự án: tiêu đề SPDX (`theme.properties` đổi từ dòng văn xuôi) |
| `docs/masterplan/uiux-v1.0/Design-Review.html`, `prototype/index.template.html`, `prototype/index.html` | 3 | Chú thích SPDX đặt sau `<!doctype html>`; `index.html` dựng lại bằng `build.py` |
| `apps/web/prisma/migrations/migration_lock.toml`, `apps/staff-mobile/gradle/wrapper/gradle-wrapper.properties` | 2 | Danh sách cho phép (`generated`: Prisma ghi; `third-party`: Gradle wrapper, Apache-2.0 ở `REUSE.toml:43-47`) |
| `REUSE.toml:39` | 1 | Năm bản quyền của phông Be Vietnam Pro đổi từ 2019 sang 2021 cho khớp `OFL.txt` đi kèm (mục 6) |

Tệp `.bak`/`-v2` không được tạo. Tệp tiêu đề cũ ở 3 tệp sidecar-hoá (`ci.yml`, hai tệp compose) vẫn giữ dòng văn xuôi cũ cạnh `.license`.

## 4. Tệp của bên thứ ba nằm trong cây

| Tệp | Chủ bản quyền | Giấy phép | Nguồn / bằng chứng |
|-----|---------------|-----------|--------------------|
| `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` | The Flutter Authors (2014) | BSD-3-Clause | Nội dung (một dòng `#import "GeneratedPluginRegistrant.h"`) trùng từng byte với `packages/flutter_tools/templates/app/ios.tmpl/Runner/Runner-Bridging-Header.h` của Flutter tại commit `cc0734ac716fbb8b90f3f9db8020958b1553afa7`, đúng commit ghi ở `apps/hub-mobile/.metadata:7`; ID `74858FAD1ED2DC5600515810` ở `apps/hub-mobile/ios/Runner.xcodeproj/project.pbxproj:49` là ID của khuôn; `LICENSE` của Flutter cùng commit (https://raw.githubusercontent.com/flutter/flutter/cc0734ac716fbb8b90f3f9db8020958b1553afa7/LICENSE, đọc ngày 2026-12-06) mở đầu bằng `Copyright 2014 The Flutter Authors. All rights reserved.` (BSD-3-Clause) |
| Mọi tệp khác do `flutter create` viết trong `apps/hub-mobile` (37 tệp; danh sách đầy đủ ở `REUSE.toml` và `scripts/license-header-allowlist.txt`, cộng 8 tệp có tiêu đề trong tệp) | The Flutter Authors (2014); tệp dự án đã sửa hoặc khuôn đã điền giá trị (`project.pbxproj`, `Runner.xcscheme`, `Info.plist`, `AndroidManifest.xml` chính, `gradle-wrapper.properties`, `MainActivity.kt`, `settings.gradle.kts`, `app/build.gradle.kts`, `analysis_options.yaml`, `.metadata`) thêm `2026 OpenTea Developers` | BSD-3-Clause | Một quy tắc cho cả nhóm: so từng tệp với khuôn của Flutter tại commit `cc0734ac716fbb8b90f3f9db8020958b1553afa7` (`packages/flutter_tools/templates/app/...`, lấy từ raw.githubusercontent.com ngày 2026-12-06, sau khi bỏ hai dòng SPDX). 25 tệp trùng từng byte với khuôn (ví dụ `ios/Flutter/Debug.xcconfig`, `ios/Runner/AppDelegate.swift`, `ios/Runner/SceneDelegate.swift`, `android/build.gradle.kts`, các `styles.xml`, `launch_background.xml`, hai `.gitignore`, hai `Contents.json`) và 2 tệp chỉ khác khuôn ở dấu xuống dòng cuối (`LaunchImage.imageset/README.md`) hoặc ở các khối điều kiện của khuôn mà công cụ đã giải (`ios/RunnerTests/RunnerTests.swift`, không có sửa của dự án, không có giá trị điền vào), nên chỉ ghi Flutter Authors. 9 tệp khác khuôn ở chỗ khuôn dùng biến (`{{androidIdentifier}}`, `{{projectName}}`, phiên bản Gradle/AGP/Kotlin, điều kiện) hoặc dự án thêm dòng (quyền INTERNET/CAMERA, `appAuthRedirectScheme`, `CFBundleURLTypes`, `formatter: page_width: 120`) nên ghi cả hai chủ. `.metadata`: không so với khuôn, phân loại "theo cấu trúc, chưa so" (tệp do công cụ `flutter` ghi). Biểu tượng PNG (`AppIcon.appiconset`, `mipmap-*`) không so được (khuôn dùng `.img.tmpl`), vẫn nằm dưới chú thích MIT phủ toàn bộ: chưa xác minh |
| `apps/staff-desktop/src/TeaStaff.Desktop/AssemblyInfo.cs` | .NET Foundation and Contributors | MIT | Toàn bộ tệp là khối `ThemeInfo` của khuôn WPF (`dotnet new wpf`), không có dòng nào của tác giả ứng dụng; các tệp cùng thư mục ghi `Vu Dinh Dat`. Giấy phép MIT của kho `dotnet/wpf`: https://raw.githubusercontent.com/dotnet/wpf/main/LICENSE.TXT, đọc ngày 2026-12-06, `Copyright (c) .NET Foundation and Contributors`. Chưa so tệp này với một tệp khuôn cụ thể: "theo cấu trúc, chưa so" |
| `apps/staff-mobile/gradlew`, `apps/staff-mobile/gradlew.bat` | the original authors (Gradle) | Apache-2.0 | `apps/staff-mobile/gradlew:4,18`, `apps/staff-mobile/gradlew.bat:16` |
| `apps/staff-mobile/gradle/wrapper/gradle-wrapper.jar`, `.properties` | the original authors (Gradle), 2015-2021 | Apache-2.0 | `REUSE.toml:43-47` |
| Be Vietnam Pro (4 thư mục, mục 6) | The Be Vietnam Pro Project Authors, 2021 | OFL-1.1 | `REUSE.toml:36-40` |
| `piper-voices/vi_VN-vais1000-medium.onnx.json` | Rhasspy contributors; tác giả kho VAIS-1000 | CC-BY-4.0 | `REUSE.toml:29-33`; thẻ mô hình https://huggingface.co/rhasspy/piper-voices/raw/main/vi/vi_VN/vais1000/medium/MODEL_CARD (đọc ngày 2026-12-06) ghi `License: https://creativecommons.org/licenses/by/4.0/` |
| `ai-models/class_names.txt` | CuongKenn và ICTU-OpenAgri Contributors | MIT | `REUSE.toml:22-26`, `ai-models/ATTRIBUTION.md:19-23`; `LICENSE` của kho gốc (https://raw.githubusercontent.com/CuongKenn/ICTU-OpenAgri/main/LICENSE, đọc ngày 2026-12-06) ghi `MIT License` và `Copyright (c) 2025 CuongKenn and ICTU-OpenAgri Contributors` |
| `platform/demo/reference/*/weather.csv` (3 tệp) | Open-Meteo.com | CC-BY-4.0 | `REUSE.toml:51-55`; ghi công trong `SOURCES.md` từng thư mục |
| `apps/staff-desktop`, `apps/staff-mobile`, `apps/tea-iot` (tệp có `SPDX-FileCopyrightText: 2026 Vu Dinh Dat`) | Vu Dinh Dat | MIT | `apps/*/LICENSE:3`; tiêu đề trong tệp, ví dụ `apps/staff-desktop/src/TeaStaff.Core/Domain/Enums.cs:2`. Khác chủ bản quyền với `LICENSE` gốc (`OpenTea Developers`) nhưng cùng MIT |

Mã định danh SPDX ngoài `MIT` trong tiêu đề tệp: `Apache-2.0` ở hai tệp `gradlew`/`gradlew.bat`, và `BSD-3-Clause` ở 8 tệp của `apps/hub-mobile` (4 chỉ Flutter Authors: `AppDelegate.swift`, `SceneDelegate.swift`, `RunnerTests.swift`, `android/build.gradle.kts`; 4 thêm OpenTea Developers: `MainActivity.kt`, `settings.gradle.kts`, `app/build.gradle.kts`, `analysis_options.yaml`). Số 8 đếm bằng lệnh: tìm các tệp theo dõi có dòng `BSD-3-Clause` ở đầu tệp, trừ các tệp `.license`. Quét bằng một đoạn Python đọc 3000 byte đầu mỗi tệp theo dõi.

## 5. Copyleft

Kiểm tra: không có tệp GPL/LGPL/AGPL nào nằm trong cây. Lệnh: `grep -rIl -e "GNU General Public License" -e "GNU Lesser General" -e "GPL-" -e "AGPL" .`
chỉ trả về tài liệu (README, `DEPENDENCIES.md`, `docs/`), `docker/docker-compose.yml` (một dòng chú thích), `platform/cli/dxos_cli/manifest.py`
(danh sách mã giấy phép) và `platform/builder/allowed-requirements.txt` (một chú thích). Không có tệp văn bản giấy phép GPL, và `LICENSES/` chỉ có
Apache-2.0, BSD-3-Clause, CC-BY-4.0, MIT, OFL-1.1.

Thành phần copyleft dự án dùng (theo `DEPENDENCIES.md`), tất cả chạy như chương trình riêng hoặc thư viện liên kết động chưa sửa, không sao chép mã vào cây:

| Thành phần | Giấy phép | Cách dùng | Bằng chứng |
|------------|-----------|-----------|------------|
| PostGIS 3.7.0 | GPL-2.0-or-later | Gói `postgresql-16-postgis-3` cài trong image PostgreSQL, chạy như một phần của máy chủ cơ sở dữ liệu | `DEPENDENCIES.md:127`, `platform/postgres/Dockerfile:5` |
| ClamAV 1.4.6 | GPL-2.0 | Image `clamav/clamav-debian:1.4.6`, dịch vụ mạng riêng, không liên kết | `DEPENDENCIES.md:134`, `docker/docker-compose.yml:397` |
| poppler-utils | GPL-2.0 hoặc GPL-3.0 | `pdftotext`/`pdftoppm` gọi như chương trình riêng trong image `miniapps/ocop-dossier` | `DEPENDENCIES.md:218`, `miniapps/ocop-dossier/Dockerfile` |
| psycopg[binary] 3.3.6 | LGPL-3.0 | Thư viện Python liên kết động, không sửa, trong `dxos-cli`, `dxos-dataops`, `dxos-scanner` và các mini-app | `platform/cli/requirements.txt:6`, `platform/dataops/requirements.txt:7`, `platform/scanner/requirements.txt:5`, `DEPENDENCIES.md:154` |
| git (gói Ubuntu) | GPL-2.0 | Chỉ trong image tùy chọn `dxos-builder` (cùng Node.js, npm), dùng như chương trình riêng cho công cụ lập trình, không liên kết, không sao chép mã | `DEPENDENCIES.md:350` |
| fsfe/reuse-action v6.0.0 | GPL-3.0-or-later | Công cụ CI, không nằm trong sản phẩm | `DEPENDENCIES.md:415`, `.github/workflows/ci.yml:387` |

Mosquitto (`eclipse-mosquitto:2.1.2-alpine`) là EPL-2.0 (`DEPENDENCIES.md:140`), không phải GPL; chạy như dịch vụ mạng riêng.
Dòng chú thích cũ của `docker/docker-compose.yml` nói MinIO là AGPL-3.0 đã bị xoá: MinIO không còn trong compose, dịch vụ lưu trữ là SeaweedFS (Apache-2.0, `docker/docker-compose.yml:372`).

## 6. Mô hình AI và giọng đọc

| Tệp | Trong git? | Lấy từ đâu | Giấy phép và nguồn theo kho |
|-----|-----------|------------|------------------------------|
| `ai-models/leaf_disease_model.keras` | Không | `download-model.sh` (`BASE_URL`, dòng 14) tải từ bản phát hành `models-2026.11`, kiểm SHA-256 ở `models.sha256:1` | MIT, CuongKenn/ICTU-OpenAgri (`ai-models/ATTRIBUTION.md:5-13`, `REUSE.toml:22-26`) |
| `ai-models/class_names.txt` | Có | Sao từ ICTU-OpenAgri | MIT (như trên) |
| `ai-models/tea_leaf_model.keras` | Không | `download-model.sh`, `models.sha256:2` | MIT, OpenTea; trọng số dẫn xuất từ ba tập dữ liệu CC BY 4.0 (Kimutai và Förster; Islam; Billah và cộng sự) và trọng số ImageNet MobileNetV2 (Apache-2.0): `ai-models/ATTRIBUTION.md:28-57` |
| `ai-models/tea_class_names.txt`, `tea_class_names_vi.json`, `ai-models/tea/*` | Có | Do dự án viết | MIT (`ai-models/ATTRIBUTION.md:34`); không có ảnh huấn luyện trong kho (`ai-models/ATTRIBUTION.md:49`) |
| `piper-voices/vi_VN-vais1000-medium.onnx` | Không (chỉ `.onnx.json` có trong git) | `download-model.sh`, `models.sha256:3` | CC-BY-4.0, rhasspy/piper-voices, tập VAIS-1000 (`REUSE.toml:29-33`, `DEPENDENCIES.md:146`); thẻ mô hình ở upstream (URL ở mục 4, đọc ngày 2026-12-06) nêu giọng này "Finetuned from the U.S. English hifi_tts_92 base model" (giấy phép của tập Hi-Fi TTS chưa kiểm, xem mục 8) |
| `qwen2.5:0.5b` | Không | `ollama-init` kéo về khi chạy | Apache-2.0 theo `DEPENDENCIES.md:142` (chưa kiểm ở upstream, mục 8) |
| `ggml-small.bin`, `ggml-base.bin`, `ggml-medium.bin` | Không | `stt-init` tải từ `ggerganov/whisper.cpp` ở commit cố định | MIT theo `DEPENDENCIES.md:145` (chưa kiểm ở upstream, mục 8) |

`download-model.sh` và `download-model.ps1:8` cùng trỏ tới `https://github.com/maiychrus25/OpenCoop-DX-OS/releases/download/models-2026.11`. Mỗi tệp tải về bị xoá và script thoát lỗi
nếu SHA-256 khác `models.sha256` (`download-model.sh:39-42`).

Phông chữ Be Vietnam Pro, OFL-1.1: bốn thư mục (`apps/hub-mobile/assets/fonts`, `apps/web/src/app/fonts`, `docker/keycloak/themes/agrimarket/login/resources/fonts`,
`site/assets/fonts`) đều có tệp giấy phép (`OFL.txt` hoặc `OFL-1.1.txt`) mở đầu bằng `Copyright 2021 The Be Vietnam Pro Project Authors (https://github.com/bettergui/BeVietnamPro)` và
câu `This Font Software is licensed under the SIL Open Font License, Version 1.1.` Dòng bản quyền này khớp `OFL.txt` ở upstream (`bettergui/BeVietnamPro`, nhánh main, kiểm ngày 2026-12-06).
Trước khi sửa, `REUSE.toml:39` ghi `2019`: sai so với các tệp OFL đi kèm, nay là `2021`. `LICENSES/OFL-1.1.txt` có mặt.

## 7. Phát hiện cần chủ dự án quyết định

1. **Tệp do `flutter create` viết (quyết định của người điều phối, chủ dự án có thể đổi).** Các tệp khuôn trong `apps/hub-mobile` được xếp BSD-3-Clause, `The Flutter Authors`, theo
   một quy tắc (mục 4): đã so với khuôn tại revision ghi ở `apps/hub-mobile/.metadata:7`; tệp dự án đã sửa thêm `OpenTea Developers`. Chưa xác minh từ kho này rằng mã sinh ra từ khuôn thuộc BSD-3-Clause
   chứ không thuộc người dùng công cụ; xếp vào BSD-3-Clause là cách giữ nguyên thông báo bản quyền của khuôn. Nếu chủ dự án quyết định ngược lại, đổi hai chú thích `REUSE.toml` và tiêu đề của 8 tệp.
2. **Chủ bản quyền không đồng nhất.** `LICENSE:3` ghi `OpenTea Developers`; `apps/staff-desktop/LICENSE`, `apps/staff-mobile/LICENSE`, `apps/tea-iot/LICENSE` ghi `Vu Dinh Dat`,
   và 135 tệp mang `SPDX-FileCopyrightText: 2026 Vu Dinh Dat`. Cùng giấy phép MIT nên không mâu thuẫn, nhưng nên có một dòng trong `DEPENDENCIES.md` hoặc `README` nói rõ.
3. **`ai-models/ATTRIBUTION.md` còn câu cũ** "Model weights are git-ignored; download via `download-model.ps1` script" (`ai-models/ATTRIBUTION.md:94`); thực tế là `download-model.sh` hoặc `.ps1`,
   cả hai kiểm SHA-256. Tệp này thuộc phạm vi tài liệu, chưa sửa.

## 8. Chưa kiểm được

- Giấy phép upstream của `qwen2.5:0.5b`, ba mô hình ggml và tập Hi-Fi TTS (mô hình nền của giọng Piper): chỉ biết như `DEPENDENCIES.md` ghi, chưa đối chiếu nguồn gốc (cần mở trang mô hình của từng cái).
- Hành vi của Prisma khi thư mục migration có thêm tệp `.license`: Prisma chỉ đọc `migration.sql`, nhưng chưa chạy `prisma migrate deploy` ở đây (cần một PostgreSQL); các tệp `.license` ở cạnh `migration.sql`, không đổi byte của nó.
- Các bài kiểm thử Jest của `apps/web` và việc dựng Docker, Flutter, Gradle, .NET: không chạy (không có `node_modules` và không được dựng image trên máy này). Phần đổi chỉ là dòng chú thích ở đầu tệp; đã kiểm bằng
  `bash -n` cho các script shell, `py_compile` cho hai tệp Python, `reuse lint` và toàn bộ `platform/tests` (411 đạt) cùng `platform/cli/tests` (1316 đạt, 3 bỏ qua).
- Có `espeak-ng` (GPL-3.0) trong image `rhasspy/wyoming-piper:2.5.2` hay không: kho này không nói, nên không khẳng định theo hướng nào (cần kiểm nội dung image; máy này không được chạy docker).
- `AssemblyInfo.cs` của `apps/staff-desktop` có đúng là tệp khuôn của `dotnet new wpf` hay không: xếp "theo cấu trúc, chưa so". Biểu tượng PNG và `.metadata` của `apps/hub-mobile`: chưa so với khuôn (mục 4).
- Bước CI mới chưa chạy trên GitHub Actions (kho riêng tư/không có Actions); tương đương cục bộ là lệnh ở mục 1.
- Giấy phép của các gói npm/pip/go/nuget phụ thuộc, tổng kiểm Gradle wrapper, SBOM: thuộc nhánh khác.

<!-- REUSE-IgnoreEnd -->

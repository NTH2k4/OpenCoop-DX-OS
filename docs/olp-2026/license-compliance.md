<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

<!-- REUSE-IgnoreStart -->

# Báo cáo tuân thủ giấy phép (WP01)

Giấy phép của dự án là MIT (`LICENSE:1`). Báo cáo này ghi lại hiện trạng của nhánh `pof/license-compliance`: mỗi tệp git theo dõi
đã được phân loại giấy phép chưa, tệp nguồn có tự khai báo giấy phép không, thành phần bên thứ ba nào nằm trong cây, thành phần
copyleft nào được dùng và cách dùng, thành phần copyleft nằm trong mười image dự án công bố (mục 6), mô hình AI và giọng đọc, phông chữ. Mỗi nhận định đi kèm `đường-dẫn:dòng` hoặc lệnh kiểm.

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

(Bảng theo thư mục là số liệu lúc viết, tổng 5114. Tổng tệp theo dõi hiện tại sau khi thêm `scripts/generate-project-media.py` và xoá 3 ảnh thừa: 5137 = 4587 (a) + 17 (b) + 516 (c: 490 tệp không phải nguồn và 26 tệp trong danh sách cho phép) + 17 tệp `.license`, theo `python3 scripts/license-header-check.py`; `reuse lint` báo `5105 / 5105`. Lớp (c) của `apps` gồm 26 tệp trong danh sách cho phép: 24 loại `third-party` (tệp khuôn Flutter và Gradle wrapper, mục 4)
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
| `REUSE.toml:39` | 1 | Năm bản quyền của phông Be Vietnam Pro đổi từ 2019 sang 2021 cho khớp `OFL.txt` đi kèm (mục 7) |

Tệp `.bak`/`-v2` không được tạo. Tệp tiêu đề cũ ở 3 tệp sidecar-hoá (`ci.yml`, hai tệp compose) vẫn giữ dòng văn xuôi cũ cạnh `.license`.

## 4. Tệp của bên thứ ba nằm trong cây

| Tệp | Chủ bản quyền | Giấy phép | Nguồn / bằng chứng |
|-----|---------------|-----------|--------------------|
| `apps/hub-mobile/ios/Runner/Runner-Bridging-Header.h` | The Flutter Authors (2014) | BSD-3-Clause | Nội dung (một dòng `#import "GeneratedPluginRegistrant.h"`) trùng từng byte với `packages/flutter_tools/templates/app/ios.tmpl/Runner/Runner-Bridging-Header.h` của Flutter tại commit `cc0734ac716fbb8b90f3f9db8020958b1553afa7`, đúng commit ghi ở `apps/hub-mobile/.metadata:7`; ID `74858FAD1ED2DC5600515810` ở `apps/hub-mobile/ios/Runner.xcodeproj/project.pbxproj:49` là ID của khuôn; `LICENSE` của Flutter cùng commit (https://raw.githubusercontent.com/flutter/flutter/cc0734ac716fbb8b90f3f9db8020958b1553afa7/LICENSE, đọc ngày 2026-12-06) mở đầu bằng `Copyright 2014 The Flutter Authors. All rights reserved.` (BSD-3-Clause) |
| Mọi tệp khác do `flutter create` viết trong `apps/hub-mobile` (37 tệp; danh sách đầy đủ ở `REUSE.toml` và `scripts/license-header-allowlist.txt`, cộng 8 tệp có tiêu đề trong tệp) | The Flutter Authors (2014); tệp dự án đã sửa hoặc khuôn đã điền giá trị (`project.pbxproj`, `Runner.xcscheme`, `Info.plist`, `AndroidManifest.xml` chính, `gradle-wrapper.properties`, `MainActivity.kt`, `settings.gradle.kts`, `app/build.gradle.kts`, `analysis_options.yaml`, `.metadata`) thêm `2026 OpenTea Developers` | BSD-3-Clause | Một quy tắc cho cả nhóm: so từng tệp với khuôn của Flutter tại commit `cc0734ac716fbb8b90f3f9db8020958b1553afa7` (`packages/flutter_tools/templates/app/...`, lấy từ raw.githubusercontent.com ngày 2026-12-06, sau khi bỏ hai dòng SPDX). 25 tệp trùng từng byte với khuôn (ví dụ `ios/Flutter/Debug.xcconfig`, `ios/Runner/AppDelegate.swift`, `ios/Runner/SceneDelegate.swift`, `android/build.gradle.kts`, các `styles.xml`, `launch_background.xml`, hai `.gitignore`, hai `Contents.json`) và 2 tệp chỉ khác khuôn ở dấu xuống dòng cuối (`LaunchImage.imageset/README.md`) hoặc ở các khối điều kiện của khuôn mà công cụ đã giải (`ios/RunnerTests/RunnerTests.swift`, không có sửa của dự án, không có giá trị điền vào), nên chỉ ghi Flutter Authors. 9 tệp khác khuôn ở chỗ khuôn dùng biến (`{{androidIdentifier}}`, `{{projectName}}`, phiên bản Gradle/AGP/Kotlin, điều kiện) hoặc dự án thêm dòng (quyền INTERNET/CAMERA, `appAuthRedirectScheme`, `CFBundleURLTypes`, `formatter: page_width: 120`) nên ghi cả hai chủ. `.metadata`: không so với khuôn, phân loại "theo cấu trúc, chưa so" (tệp do công cụ `flutter` ghi). Biểu tượng PNG (`AppIcon.appiconset`, `mipmap-*`) không so được (khuôn dùng `.img.tmpl`), vẫn nằm dưới chú thích MIT phủ toàn bộ: chưa xác minh |
| `apps/staff-desktop/src/TeaStaff.Desktop/AssemblyInfo.cs` | .NET Foundation and Contributors | MIT | Toàn bộ tệp là khối `ThemeInfo` của khuôn WPF (`dotnet new wpf`), không có dòng nào của tác giả ứng dụng; các tệp cùng thư mục ghi `Vu Dinh Dat`. Giấy phép MIT của kho `dotnet/wpf`: https://raw.githubusercontent.com/dotnet/wpf/main/LICENSE.TXT, đọc ngày 2026-12-06, `Copyright (c) .NET Foundation and Contributors`. Chưa so tệp này với một tệp khuôn cụ thể: "theo cấu trúc, chưa so" |
| `apps/staff-mobile/gradlew`, `apps/staff-mobile/gradlew.bat` | the original authors (Gradle) | Apache-2.0 | `apps/staff-mobile/gradlew:4,18`, `apps/staff-mobile/gradlew.bat:16` |
| `apps/staff-mobile/gradle/wrapper/gradle-wrapper.jar`, `.properties` | the original authors (Gradle), 2015-2021 | Apache-2.0 | `REUSE.toml:43-47` |
| Be Vietnam Pro (5 thư mục, mục 7; thư mục thứ năm là `miniapps/dragon-fruit/static/fonts`) | The Be Vietnam Pro Project Authors, 2021 | OFL-1.1 | `REUSE.toml:36-40` |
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
| git (gói Ubuntu trong `dxos-builder`; gói Debian trong `dxos-migrate`) | GPL-2.0 | Trong image tùy chọn `dxos-builder` (cùng Node.js, npm) và, qua image nền `buildpack-deps:bookworm` của `node:20.19.5-bookworm`, trong image `dxos-migrate` đã công bố (mục 6.3); dùng như chương trình riêng, không liên kết, không sao chép mã | `DEPENDENCIES.md:350` (chỉ nêu `dxos-builder`), `apps/web/prisma/Dockerfile:4` |
| fsfe/reuse-action v6.0.0 | GPL-3.0-or-later | Công cụ CI, không nằm trong sản phẩm | `DEPENDENCIES.md:415`, `.github/workflows/ci.yml:387` |

Mosquitto (`eclipse-mosquitto:2.1.2-alpine`) là EPL-2.0 (`DEPENDENCIES.md:140`), không phải GPL; chạy như dịch vụ mạng riêng.
Dòng chú thích cũ của `docker/docker-compose.yml` nói MinIO là AGPL-3.0 đã bị xoá: MinIO không còn trong compose, dịch vụ lưu trữ là SeaweedFS (Apache-2.0, `docker/docker-compose.yml:372`).

Mục này chỉ trả lời câu hỏi về mã nguồn của dự án (giấy phép copyleft của thành phần được dùng có buộc mã MIT của dự án phải đổi giấy phép hay không). Câu hỏi thứ hai, dự án phải làm gì khi tự công bố image chứa các thành phần ấy, nằm ở mục 6.

## 6. Phân phối image: nghĩa vụ khi tái phân phối thành phần GPL và LGPL

Ngày đọc nguồn: 2026-12-06, trên nhánh `docs/pof-image-copyleft` (gốc `origin/main` = `0a0cef4d`, bản `v2.0.0`). Mọi dữ kiện dưới đây lấy từ tệp trong cây hoặc từ trang chính thức của upstream đã mở trong phiên làm việc này. Không chạy image nào (không `docker pull`, `docker run`, `docker inspect`), nên điều gì chỉ nhìn thấy khi mở image được ghi `CHƯA KIỂM` kèm lệnh sẽ kiểm (mục 6.7). Mục này là bản kiểm kê, không phải tư vấn pháp lý và không kết luận dự án đã tuân thủ.

### 6.1 Phạm vi: mười image dự án tự công bố

`.github/workflows/release.yml:56-75` (khi đẩy thẻ `vX.Y.Z`) và `.github/workflows/docker-publish.yml:26-45` (bản `edge`, `sha-<mã ngắn>` của `main`) đều dựng và đẩy lên `ghcr.io` mười image `ghcr.io/maiychrus25/opencoop-dx-os-<dịch vụ>`; thẻ bản phát hành là `X.Y.Z` và `X.Y` (`release.yml:100-101`). Hai quy trình không có khoá `platforms:`, nên nền tảng là của máy chạy (`ubuntu-latest`); image một nền tảng (amd64) là suy luận, `CHƯA KIỂM`. `release-acceptance.yml:125-127` dựng cùng các ngữ cảnh với `push: false`, không công bố gì. Không Dockerfile nào ghim digest của image nền (`grep "@sha256"` trên mười Dockerfile: 0 kết quả), nên "phiên bản của hệ điều hành" là thứ thẻ nền chứa lúc dựng.

Mục này kiểm các image của bản `2.0.0` (kho ở thẻ `v2.0.0`). Chưa kiểm: các phiên bản trước và các thẻ trôi `edge`, `latest`, `sha-*`. Theo điều phối viên (chuyển lại lệnh của chủ dự án ngày 2026-12-06; tác giả mục này không tự kiểm được danh sách gói trên GHCR), các gói cũ `opentea-dx-os-*` đã bị xoá, mười gói `opencoop-dx-os-*` còn các phiên bản từ 1.27.0 đến 2.0.0 cùng các thẻ trôi nói trên; mọi bản còn tải được và chưa nằm trong bảng 6.3 chưa được kiểm.

Ngoài phạm vi vì dự án không công bố: ClamAV `clamav/clamav-debian:1.4.6` và các image upstream khác mà compose kéo về (do upstream phân phối); chương trình `poppler-utils` (`pdftotext`/`pdftoppm`) chỉ nằm trong image mini-app `miniapps/ocop-dossier/Dockerfile:8` (không trong matrix nào), riêng thư viện `libpoppler126` CÓ trong image `postgres`, kéo theo bởi `libgdal39` (mục 6.3); `git` trong image tuỳ chọn `platform/builder/Dockerfile:10-11` (cũng không). Mini-app, trình dựng và các image khác do người dùng tự dựng từ nguồn thì người dùng là bên phân phối của bản họ dựng.

| Dịch vụ | Ngữ cảnh dựng | Image nền (thẻ, không digest) | Gói hệ thống cài thêm | Phụ thuộc ngôn ngữ đi vào image | Tải lúc dựng |
|---------|---------------|-------------------------------|-----------------------|---------------------------------|--------------|
| `web` | `apps/web` | giai đoạn chạy `node:20-alpine` (`Dockerfile:16`); giai đoạn `builder` (`:4`) không đi vào image | `apk add openssl` (`:20`) | `.next/standalone` copy từ `builder` (`:21-23`); `package-lock.json` 1219 gói (692 không phải gói dev; image chỉ chứa phần Next.js nhặt vào `.next/standalone`) | `npm install` ở `builder` (không đi vào image) |
| `api` | `apps/disease-api` | `python:3.11-slim` (`Dockerfile:4`) | không | `requirements.txt`: fastapi, opentelemetry-api, uvicorn, python-multipart, Pillow, numpy, tensorflow, keras | `pip install` (`:9`) |
| `postgres` | `platform/postgres` | `postgres:16.14-bookworm` (`Dockerfile:3`) | `apt-get install postgresql-16-postgis-3 postgresql-16-pgvector` (`:4-6`) | không | gói `apt` |
| `scanner` | `platform/scanner` | `python:3.12.15-slim-bookworm` (`:3`) | không (`useradd`) | `requirements.txt`: minio 7.2.20, psycopg[binary] 3.3.6 | `pip install` (`:7`) |
| `migrate` | `apps/web/prisma` | `node:20.19.5-bookworm` (`:4`) | không | `npm install -g prisma@5.22.0` (`:5`) | `npm` (cả trình tải động cơ Prisma nếu có: `CHƯA KIỂM`) |
| `dataops` | `platform/dataops` | `python:3.12.15-slim-bookworm` (`:3`) | không | `requirements.txt`: paho-mqtt 2.2.0, duckdb 2.0.0, minio 7.2.20, psycopg[binary] 3.3.6 | `pip`; `INSTALL httpfs` của DuckDB (`:12`, tải nhị phân phần mở rộng) |
| `agent` | `platform/agent` | `python:3.12.15-slim-bookworm` (`:4`) | không | chỉ thư viện chuẩn Python (`:3`) | không |
| `telegram` | `platform/telegram` | `python:3.12.15-slim-bookworm` (`:4`) | không | chỉ thư viện chuẩn Python (`:3`) | không |
| `zalo` | `platform/zalo` | `python:3.12.15-slim-bookworm` (`:4`) | không | chỉ thư viện chuẩn Python (`:3`) | không |
| `outbox` | `platform/outbox` | giai đoạn chạy `FROM scratch` (`:11`); `golang:1.27-alpine` (`:3`) chỉ để dựng | không | một tệp Go tĩnh; `go.mod`: `jackc/pgx/v5 v5.13.0` và 5 gói gián tiếp | `go mod download` ở giai đoạn dựng |

Dự án không sửa thành phần copyleft nào: mười Dockerfile chỉ cài gói của distro hoặc `pip`/`npm` đúng như trên; không có `patch`, `sed -i` hay `COPY` đè tệp của thành phần bên thứ ba. Không Dockerfile nào chép `LICENSE`, `THIRD_PARTY_NOTICES.md` hay `DEPENDENCIES.md` của dự án vào image (đã tìm `LICENSE` trong mười Dockerfile: 0 kết quả), nên bản MIT của dự án không nằm trong image.

### 6.2 Điều các văn bản giấy phép nói (đọc tại gnu.org ngày 2026-12-06)

- GPL-2.0 điều 3 (`https://www.gnu.org/licenses/old-licenses/gpl-2.0.txt`): kèm nhị phân phải làm một trong ba: (a) kèm mã nguồn tương ứng đầy đủ đọc được bằng máy; (b) kèm lời đề nghị bằng văn bản, hiệu lực ít nhất ba năm, trao mã nguồn cho bất kỳ bên thứ ba nào, thu phí không quá chi phí vật lý; (c) kèm thông tin về lời đề nghị mình nhận được (chỉ cho phân phối phi thương mại và chỉ khi mình nhận nhị phân kèm lời đề nghị). Đoạn cuối điều 3: nếu nhị phân được phân phối bằng cách cho sao chép từ một nơi chỉ định, thì cho sao chép mã nguồn từ cùng nơi đó cũng tính là phân phối mã nguồn.
- GPL-3.0 điều 6 (`https://www.gnu.org/licenses/gpl-3.0.txt`): phương án (d) cho phép phân phối nhị phân bằng cách cho truy cập từ một nơi chỉ định, và cho truy cập tương đương tới mã nguồn tương ứng "in the same way through the same place at no further charge"; nếu nơi đó là máy chủ mạng, mã nguồn có thể ở máy chủ khác "(operated by you or a third party)" miễn là máy chủ đó "supports equivalent copying facilities" và có "clear directions next to the object code saying where to find the Corresponding Source", và bên phân phối vẫn phải bảo đảm mã nguồn sẵn có "for as long as needed". Các phương án (a) và (b) dành cho sản phẩm vật lý; (b) cần lời đề nghị bằng văn bản có hiệu lực ít nhất ba năm.
- LGPL-3.0 (`https://www.gnu.org/licenses/lgpl-3.0.txt`): điều 4 (Combined Works) yêu cầu thông báo nổi bật rằng thư viện được dùng và thuộc giấy phép này (4a), kèm bản sao GPL và văn bản LGPL (4b), rồi một trong hai: 4d0 trao mã nguồn tối thiểu cùng mã ứng dụng để liên kết lại, hoặc 4d1 dùng cơ chế thư viện chia sẻ phù hợp; 4e: thông tin cài đặt khi điều 6 của GPL đòi. Điều kiện mở đầu của điều 4 là các điều khoản chọn "do not restrict modification of the portions of the Library contained in the Combined Work and reverse engineering for debugging such modifications"; 4c: thông báo bản quyền của thư viện khi chương trình hiển thị thông báo; 4d1 chỉ tính khi cơ chế "uses at run time a copy of the Library already present on the user's computer system", mà trong một image người phân phối tự đưa thư viện vào. Việc phân phối chính mã đối tượng của thư viện (wheel `psycopg_binary`) là hành vi theo điều 6 của GPL-3.0, vì LGPL-3.0 gộp các điều khoản của GPL-3.0; bản LGPL-3.0 trong wheel chỉ kèm văn bản LGPL, không kèm văn bản GPL-3.0 mà 4b nêu. Điều 3 áp dụng cho mã đối tượng có chứa tư liệu từ tệp tiêu đề của thư viện. Văn bản LGPL-3.0 tự nói nó "incorporates the terms and conditions of version 3 of the GNU General Public License, supplemented by the additional permissions" (phần mở đầu của văn bản).
- LGPL-2.1 (`https://www.gnu.org/licenses/old-licenses/lgpl-2.1.txt`; bản sao đọc tại gnu.org trong phiên này, lần đọc lại cuối bị hết thời gian chờ) điều 4: phân phối thư viện ở dạng mã đối tượng phải kèm mã nguồn tương ứng đọc được bằng máy; nếu cho sao chép nhị phân từ một nơi chỉ định thì cho sao chép mã nguồn từ cùng nơi ấy là đủ. Điều 4 không có phương án lời đề nghị hay máy chủ khác; điều 3 cho phép áp dụng GPL thay LGPL cho một bản sao.
- "or later": người được cấp phép (kể cả dự án khi phân phối) được chọn điều khoản của bản sau. Dự án chưa chọn. Vì vậy với thành phần GPL-2.0-or-later và LGPL-2.x-or-later, phương án 6(d) của GPL-3.0 chỉ dùng được nếu dự án chọn theo bản 3; nếu không chọn thì áp dụng GPL-2.0 điều 3 hoặc LGPL-2.1 điều 4, cả hai không có phương án "máy chủ khác". Việc chọn là quyết định của chủ dự án.
- Các điều trên nói về văn bản giấy phép và mã nguồn của chính thành phần copyleft đi kèm nhị phân của nó. Tài liệu này chỉ liệt kê giấy phép mỗi thành phần mang và dự án đang làm gì; không kết luận điều khoản nào áp dụng cho trường hợp cụ thể nào.

### 6.3 Thành phần copyleft thực sự nằm trong image

Cột "Giấy phép" lấy từ nguồn ghi ở cột đó (không lấy từ trí nhớ). `debian/copyright` = tệp bản quyền của gói nguồn Debian/PGDG; ký hiệu `GPL-2+` là GPL-2.0-or-later, `LGPL-2+` là LGPL-2.0-or-later, `LGPL-2.1+` là LGPL-2.1-or-later, `GPL-3+` là GPL-3.0-or-later. Một gói nguồn thường có nhiều nhóm tệp, nên giấy phép nêu là tập các nhóm có trong tệp, không phải một nhãn cho cả gói. Cột "Sửa": dự án không sửa thành phần nào (mục 6.1), nên mọi dòng đều là "không".

| Image | Thành phần (phiên bản) | Giấy phép (nguồn) | Sửa | Chỗ văn bản giấy phép | Chỗ mã nguồn | Dự án đang làm |
|-------|------------------------|-------------------|-----|------------------------|--------------|------|
| `postgres` | PostGIS 3.7.0 (gói PGDG `postgresql-16-postgis-3` `3.7.0+dfsg-2.pgdg12+1` ở chỉ mục `bookworm-pgdg` đọc 2026-12-06; Dockerfile không ghim nên bản trong image là bản chỉ mục có lúc dựng) | `debian/copyright`: GPL-2+ cho nhóm tệp chính, GPL-3+ cho hai tệp bộ phân tích sinh tự động `liblwgeom/lwin_wkt_parse.{c,h}` (đầu tệp upstream `lwin_wkt_parse.c` ghi GPL-3.0-or-later kèm ngoại lệ Bison: GPL-3.0-or-later WITH Bison-exception-2.2; `debian/copyright` chỉ ghi GPL-3+), ngoài ra Expat, Apache-2.0, BSL-1.0, ISC, BSD-3-Clause. Không có nhóm GPL-2.0-only | không | D | SP (`postgis_3.7.0+dfsg-2.pgdg12+1.dsc`, `.debian.tar.xz`, `postgis_3.7.0+dfsg.orig.tar.xz`); upstream: `https://download.osgeo.org/postgis/source/postgis-3.7.0.tar.gz` | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `postgres` | `libgeos-c1t64` 3.15.x (PostGIS phụ thuộc `>= 3.15.0`) | `debian/copyright` nguồn `geos` (3.15.1-1.pgdg12+1): LGPL-2.1+, Expat, zlib, Apache-2.0/BSL-1.0 | không | D | SP (`.../pool/main/g/geos/`) | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `postgres` | `libsfcgal2` 2.3.0 (`>= 2.3.0`) | `debian/copyright` nguồn `sfcgal` (2.3.0-1.pgdg12+1): LGPL-2+, BSD-3-Clause. `sfcgal_2.3.0-1.pgdg12+1.dsc` có `Build-Depends: ... libcgal-dev (>= 5.3) ...`: CGAL được biên dịch vào thư viện (hàng CGAL dưới) | không | D | SP (`.../pool/main/s/sfcgal/`) | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `postgres` | `libgmp10` 6.2.1 (`>= 2:6.2.1+dfsg1-1.1`) | `debian/copyright` nguồn `gmp` 2:6.2.1+dfsg1-1.1 (bookworm): hỗn hợp GPL-3+, "GPL-2+ or LGPL-3+", LGPL-3+, GPL-2+ | không | D | SD | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `postgres` | `libproj25` 9.9.0 và `libgdal39` 3.13.x (PGDG) | `debian/copyright` nguồn `proj` có nhóm GPL-2+ và "GPL-3+ with Bison exception" (các tệp nào, có nằm trong thư viện hay chỉ trong cây dựng: `CHƯA KIỂM`); nguồn `gdal` có nhóm LGPL-2+ (2) và "GPL-3+ with Bison exception" (bộ phân tích sinh tự động), còn lại MIT/BSD/Apache và khác. Trường `Depends` của `libgdal39` ở chỉ mục PGDG (49 mục) có `libpoppler126` (hàng riêng), `libmariadb3`, `libodbc2`, `libspatialite7`, `libgomp1`, `libarmadillo11` và các gói khác; giấy phép từng gói còn lại `CHƯA KIỂM` | không | D | SP (`.../pool/main/p/proj/`, `.../g/gdal/`) | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `postgres` | `libpoppler126` 22.12.0 (Debian bookworm; trường `Depends` của `libgdal39` 3.13.3+dfsg-2.pgdg12+1 ở chỉ mục `bookworm-pgdg`, đọc 2026-12-06) | `debian/copyright` nguồn `poppler` 22.12.0-2+deb12u2: nhóm chính "GPL-2 or GPL-3" (GPL-2.0-only OR GPL-3.0-only), ngoài ra GPL-2, GPL-3, Apache-2.0 | không | D | SD | chưa có phương án (xem đoạn sau bảng) |
| `postgres` | CGAL (chỉ có tệp tiêu đề, biên dịch vào `libsfcgal2`; `sfcgal` 2.3.0-1.pgdg12+1 dựng với `libcgal-dev (>= 5.3)`; PGDG có nguồn `cgal` 6.2.1-1.pgdg12+1; bản đã dùng để dựng: `CHƯA KIỂM`) | `Installation/LICENSE` của CGAL v5.5.1: mỗi tệp là GPL hoặc LGPL, bản 3 hoặc bản sau (bản 5.5.1 chỉ để tham khảo, không chắc là bản đã dùng); `LICENSE.TXT` của PostGIS 3.7.0: "SFCGAL relies on CGAL ... GPL and LGPLV3" | không | D (`CHƯA KIỂM`) | SP (`.../pool/main/c/cgal/`) | chưa có phương án |
| `postgres` | pgvector 0.8.7 (`postgresql-16-pgvector` `0.8.7-2.pgdg12+1`) | PostgreSQL License, `debian/copyright` nguồn `pgvector`; không phải copyleft | không | D | SP; upstream `https://github.com/pgvector/pgvector/tree/v0.8.7` | không cần |
| `postgres` | Hệ điều hành `debian:bookworm-slim` (qua `postgres:16.14-bookworm`; `docker-library/postgres` `16/bookworm/Dockerfile` đọc ở `master`, `FROM debian:bookworm-slim` ở dòng 7; Dockerfile đúng bản 16.14: `CHƯA KIỂM`) cùng `libnss-wrapper`, `xz-utils`, `zstd`, `locales`, `gosu` do Dockerfile của upstream thêm | Lớp "userland Debian bookworm" (xem hàng dưới). `gosu` là Apache-2.0 (LICENSE của upstream), không copyleft | không | D (gosu: tệp LICENSE ở upstream, chỗ trong image `CHƯA KIỂM`) | SD | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `scanner`, `dataops` | `psycopg[binary]` 3.3.6 (`psycopg_binary-3.3.6`) | LGPL-3.0-only (metadata PyPI `license_expression`; `DEPENDENCIES.md:154`, `:173`) | không | P: wheel cp312 manylinux x86_64 có đúng một tệp `psycopg_binary-3.3.6.dist-info/licenses/LICENSE.txt` (văn bản LGPL-3.0, 7652 byte) | `https://github.com/psycopg/psycopg/tree/3.3.6` (thư mục `psycopg_c`) và `https://pypi.org/project/psycopg-binary/3.3.6/` (điều 6 của GPL-3.0 áp dụng cho chính mã đối tượng của thư viện; wheel chỉ kèm văn bản LGPL-3.0, không kèm văn bản GPL-3.0) | chỉ dẫn một phần; chưa là phương án đã thực hiện |
| `scanner`, `dataops` | thư viện đóng gói sẵn trong wheel `psycopg_binary.libs/`: `libpq 5.18`, `libssl 3`, `libcrypto 3`, `libgssapi_krb5`, `libkrb5`, `libk5crypto`, `libkrb5support`, `libcom_err`, `libldap`, `liblber`, `libsasl2`, `libpcre`, `libselinux`, `libkeyutils 1.5`, `libcrypt 1` (tên SONAME của wheel x86_64 đã đọc). Phiên bản theo SBOM nằm trong chính wheel (`psycopg_binary-3.3.6.dist-info/sboms/auditwheel.cdx.json`): `cyrus-sasl-lib` 2.1.26-24.el7_9, `libselinux` 2.5-15.el7, `krb5-libs` 1.15.1-55.el7_9, `pcre` 8.32-17.el7, `keyutils-libs` 1.5.8-3.el7, `libcom_err` 1.42.9-19.el7 (RPM CentOS 7); `libpq`, `libssl`/`libcrypto`, `libldap`/`liblber`, `libcrypt` không có trong SBOM, phiên bản `CHƯA KIỂM` | `libcrypt` = libxcrypt: LGPL-2.1-or-later (`LICENSING` của upstream, đọc 2026-12-06); `libkeyutils` (từ RPM CentOS `keyutils-libs` 1.5.8): LGPL-2+ và GPL-2+ theo `debian/copyright` nguồn `keyutils` 1.6.3 của Debian (đó là bản khác, chỉ để tham khảo; giấy phép của 1.5.8 `CHƯA KIỂM`). Các thư viện còn lại: không đọc giấy phép, `CHƯA KIỂM` | không | wheel không kèm văn bản hay thông báo của các thư viện này (chỉ `LICENSE.txt` của psycopg ở trên) | gói nguồn CentOS 7 ở `https://vault.centos.org/7.9.2009/{os,updates}/Source/SPackages/` (đã gọi HEAD, 200: `keyutils-1.5.8-3.el7.src.rpm`, `krb5-1.15.1-55.el7_9.src.rpm`, `cyrus-sasl-2.1.26-24.el7_9.src.rpm`); libpq, OpenSSL, OpenLDAP, libxcrypt: upstream, phiên bản `CHƯA KIỂM` | chưa có phương án (phiên bản `CHƯA KIỂM`) |
| `api` | `numpy` 2.4.6, wheel cp311 manylinux x86_64: `numpy.libs/libgfortran` và `numpy.libs/libquadmath` | `LICENSE.txt` của wheel: libgfortran = GPL-3.0-or-later WITH GCC-exception-3.1 (dòng 131-135); libquadmath = LGPL-2.1-or-later (dòng 915-919). Phần còn lại BSD-3-Clause, 0BSD, MIT, Zlib, CC0-1.0 | không | P: `numpy-2.4.6.dist-info/licenses/LICENSE.txt` (kèm văn bản GPL-3.0 và ngoại lệ GCC; với libquadmath chỉ có liên kết tới LGPL-2.1) | `https://gcc.gnu.org/git/?p=gcc.git;a=tree;f=libgfortran`, `...;f=libquadmath` (đây là cây GCC hiện hành, không phải mã nguồn tương ứng của libgfortran đã đóng trong wheel; bản GCC dựng wheel: `CHƯA KIỂM`); mã numpy: `https://github.com/numpy/numpy/releases/tag/v2.4.6` | chỉ dẫn một phần (phiên bản `CHƯA KIỂM`); chưa là phương án đã thực hiện |
| `api` | `pillow` 13.0.0 (wheel cp311 manylinux x86_64, 18 thư viện trong `pillow.libs/`) | `LICENSE` của wheel liệt kê từng thư viện đóng gói; các dòng có chữ GPL là lời cho phép chọn FreeType FTL hoặc GPL-2 (dòng 190-193) và ghi chú của xz rằng tệp GPL không thuộc `liblzma` (dòng 998-1041). Không thấy thư viện nào chỉ có copyleft; chưa đọc từng đoạn | không | P: `pillow-13.0.0.dist-info/licenses/LICENSE` | `https://github.com/python-pillow/Pillow` | không có thành phần chỉ-copyleft đã xác định |
| `api` | `tensorflow` 2.21.0 và các gói kéo theo | Apache-2.0 (metadata PyPI). Wheel TensorFlow (nhiều trăm MB) không tải để đọc; các gói kéo theo không ghim; hai tầng phụ thuộc của `tensorflow` theo bản mới nhất ngày 2026-12-06 không có GPL/LGPL, nhưng đó không phải bản trong image (`certifi` MPL-2.0 vào image `api` qua `tensorflow` → `requests`; ở `scanner`, `dataops` nó đến qua `minio`) | không | P | - | `CHƯA KIỂM` |
| `web` | Hệ điều hành Alpine của `node:20-alpine` (Dockerfile cuối ở `nodejs/docker-node` commit `0001669cfe`: `FROM alpine:3.23`; image trên Docker Hub đúng bản này: `CHƯA KIỂM`). Gói của `alpine-minirootfs-3.23.8-x86_64.tar.gz` (đọc `lib/apk/db/installed` ngày 2026-12-06): `busybox`, `busybox-binsh`, `ssl_client` 1.37.0-r30, `apk-tools`, `libapk` 3.0.9-r0, `alpine-baselayout`, `alpine-baselayout-data` 3.7.2-r0, `scanelf` 1.3.8-r2 | GPL-2.0-only (trường `L:` từng gói); `musl-utils` 1.2.5-r24: MIT AND BSD-2-Clause AND GPL-2.0-or-later | không | tarball gốc không có tệp giấy phép nào; trong image `CHƯA KIỂM` | SA (nhánh `3.23-stable`, tên nhánh `CHƯA KIỂM`) | chưa có phương án |
| `web` | `libstdc++`, `libgcc` (Alpine, `apk add libstdc++` trong Dockerfile Node của upstream) | APKBUILD nguồn `gcc` 15.2.0: GPL-2.0-or-later AND LGPL-2.1-or-later (cho cả gói nguồn; riêng libstdc++ và libgcc là GPL-3.0-or-later WITH GCC-exception-3.1 theo upstream GCC: `CHƯA KIỂM` ở đây, người rà soát ghi nhận) | không | A | SA | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `web` | Node.js (tệp nhị phân đóng gói sẵn) và các gói npm của `package-lock.json` | Node.js: MIT (`DEPENDENCIES.md:137`); `LICENSE` của Node.js (thẻ `v20.20.2`) nhắc GPL chỉ ở tệp dựng của ICU4C (`aclocal.m4`, `config.guess`, dòng 598-651), có ngoại lệ Autoconf; không có GPL nào ở mã chạy được xác định. npm: 1219 gói, 0 gói có trường `license` GPL/LGPL/AGPL (2 gói `busboy`, `streamsearch` không có trường này; registry npm ghi cả hai là MIT) | không | npm: tệp `LICENSE` trong thư mục từng gói (`CHƯA KIỂM` cho `.next/standalone`) | npm registry và kho của từng gói | không có thành phần copyleft đã xác định |
| `migrate` | Image nền `node:20.19.5-bookworm` = `FROM buildpack-deps:bookworm` (Dockerfile của upstream tại commit `16ff3548d6`, `20/bookworm/Dockerfile:1`); `buildpack-deps:bookworm` kéo theo (Dockerfile ở `master` của `docker-library/buildpack-deps`: `bookworm-curl` là `FROM debian:bookworm` (không phải slim), `bookworm-scm` cài `git`, `mercurial`, `openssh-client`, `subversion`, `procps`, rồi `buildpack-deps:bookworm` cài `gcc`, `g++`, `make`, `patch`, `imagemagick`, `libgmp-dev`, `libreadline-dev`, `libgdbm-dev`, `default-libmysqlclient-dev`, `libglib2.0-dev`, `xz-utils`..., cộng `wget`, `gnupg` từ `curl`; bản năm 2025 của các Dockerfile này `CHƯA KIỂM`; việc image `dxos-migrate` đã đẩy thực sự chứa các gói ấy: `CHƯA KIỂM`, theo Dockerfile của upstream) | `debian/copyright` bookworm: git 1:2.39.5 GPL-2+ và GPL-2 (có nhóm GPL-2.0-only); mercurial 6.3.2 GPL-2+, LGPL-2.1+; make 4.3 GPL-3+; gnupg 2.2.40 GPL-3+, LGPL; subversion 1.14.2 Apache-2.0, GPL-2+, GPL-3+; libgmp như trên; `libreadline-dev` 8.2 GPL-3+ và GPL-2+; `libgdbm-dev` 1.23 GPL-3+ và GPL-2+; gcc-12, wget, patch: tệp bản quyền dạng văn xuôi, chưa phân loại | không | D | SD | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `dataops`, `scanner`, `agent`, `telegram`, `zalo` | Hệ điều hành `python:3.12.15-slim-bookworm` = `debian:bookworm-slim` + `ca-certificates`, `netbase`, `tzdata` + các thư viện chạy mà Dockerfile của upstream giữ lại sau `ldd` (`docker-library/python` `3.12/slim-bookworm/Dockerfile:134-143`, đọc ở `master` là 3.12.16, không phải 3.12.15) | Lớp "userland Debian bookworm", xem hàng dưới. `libreadline8` (GPL-3+, `debian/copyright` nguồn `readline` 8.2-1.3) nằm trong image nếu mô-đun `readline` của Python được dựng với nó (dòng 52 cài `libreadline-dev`): `CHƯA KIỂM`; `libgdbm6` 1.23 (GPL-3+ và GPL-2+, `debian/copyright` nguồn `gdbm`) nằm trong image nếu mô-đun `dbm` của Python liên kết với nó: `CHƯA KIỂM` | không | D | SD | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `api` | Hệ điều hành `python:3.11-slim`: bí danh này ở `docker-library/official-images` (đọc 2026-12-06) đang trỏ tới `3.11/slim-trixie` (Debian 13), không phải bookworm; Debian lúc dựng bản `2.0.0`: `CHƯA KIỂM` | Lớp "userland Debian", xem hàng dưới | không | D | SD | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| Mọi image dựa Debian bookworm (`api` có thể là trixie, hàng trên) | Lớp userland Debian bookworm (lõi: `bash` 5.2.15, `coreutils` 9.1, `libc6` 2.36, `apt` 2.6.1, `dpkg` 1.21.23, `util-linux` 2.38.1, `tar`, `gzip`, `sed`, `grep`, `findutils`, `diffutils`: phiên bản ở chỉ mục `bookworm` hôm nay, bản trong image `CHƯA KIỂM`) | `debian/copyright` của từng gói nguồn: GPL-3+ (bash, coreutils, tar, gzip, sed, grep, findutils, diffutils); GPL-2 và GPL-2+ (apt, dpkg, util-linux, và `netbase` chỉ GPL-2); LGPL-2.1+ (util-linux, findutils, diffutils); `libc6` 2.36: tệp ghi dạng văn xuôi (LGPL-2.1+ của glibc theo trang upstream: `CHƯA KIỂM`). Có nhóm tệp GPL-2.0-only trong `apt`, `dpkg`, `util-linux`, `netbase` | không | D | SD | chỉ dẫn trong tài liệu này; chưa là phương án đã thực hiện |
| `outbox` | Không có hệ điều hành (`FROM scratch`); một tệp Go tĩnh | `go.mod`: `pgx` v5.13.0 MIT (`DEPENDENCIES.md:300`); `pgpassfile`, `pgservicefile`, `puddle`, `x/sync`, `x/text`: giấy phép chưa đọc, không có copyleft đã xác định; thư viện chuẩn Go: `CHƯA KIỂM` | không | image không chứa văn bản giấy phép nào | upstream từng module | không có thành phần copyleft đã xác định |

Chú giải: D = Debian ghi giấy phép của mỗi gói ở `/usr/share/doc/<gói>/copyright` ("Every package must be accompanied by a verbatim copy of its distribution license(s)": Debian Policy, mục 12.5, `https://www.debian.org/doc/debian-policy/ch-docs.html#copyright-information`); văn bản GPL-2, GPL-3, LGPL-2.1, LGPL-3 dùng chung nằm ở `/usr/share/common-licenses/` (cùng trang policy, chú thích [9]). Ảnh gốc `debian:*-slim` xoá `/usr/share/doc/*` nhưng giữ `/usr/share/doc/*/copyright` (`.slimify-excludes`, `.slimify-includes` của `debuerreotype`, kèm trong `/etc/dpkg/dpkg.cfg.d/docker`), nên đường dẫn trên vẫn đúng với image slim; có đúng như vậy trong từng image: `CHƯA KIỂM`. A = Alpine: tarball gốc 3.23.8 không chứa tệp giấy phép nào (516 mục, không có tên LICENSE/COPYING/doc); giấy phép chỉ ghi ở trường `L:` của `/lib/apk/db/installed`; trang `Apk_spec` ở wiki Alpine không nhắc giấy phép. P = các wheel Python đã đọc đều có thư mục `<gói>-<phiên bản>.dist-info/licenses/` trong `site-packages` (quan sát trong ba wheel: psycopg-binary, numpy, pillow; không phải bảo đảm của mọi gói). SD = `https://deb.debian.org/debian/pool/main/` (thư mục theo chữ cái và tên gói nguồn), `apt-get source <gói nguồn>=<phiên bản>` (cần dòng `deb-src`), `https://snapshot.debian.org/` cho phiên bản cũ, `https://sources.debian.org/src/<gói nguồn>/<phiên bản>/`; cả bốn địa chỉ trả HTTP 200. SP = `https://apt.postgresql.org/pub/repos/apt/pool/main/<chữ>/<nguồn>/`; thư mục `postgis` và `pgvector` liệt kê `.dsc`, `.debian.tar.xz` và tarball gốc; PGDG có giữ bản cũ lâu dài hay không: `CHƯA KIỂM`. SA = kho `https://gitlab.alpinelinux.org/alpine/aports` ở nhánh của bản Alpine tương ứng (Dockerfile cuối của `node:20-alpine` ở `nodejs/docker-node`, commit `0001669cfe`, là `FROM alpine:3.23`; image đang nằm trên Docker Hub có đúng là bản này không: `CHƯA KIỂM`).

Đọc văn bản giấy phép với hiện trạng ở 6.5, hôm nay không hàng nào của bảng 6.3 có một phương án trao mã nguồn được thực hiện trọn. (1) GPL-3.0 điều 6(d) cần chỉ dẫn "next to the object code"; chỉ dẫn hiện chỉ nằm trong tài liệu này, không ở trang gói GHCR hay trong image. (2) Với thành phần GPL-2.0-only, GPL-2.0 điều 3 không có phương án "máy chủ khác": mã nguồn phải đi kèm (3a), hoặc có lời đề nghị bằng văn bản (3b), hoặc nằm ở cùng nơi với nhị phân, tức là trên GHCR (đoạn cuối điều 3); 3(c) chỉ dùng được cho phân phối phi thương mại khi chính dự án nhận nhị phân kèm lời đề nghị. (3) Với thành phần LGPL-2.1, điều 4 chỉ có mã nguồn đi kèm hoặc cùng nơi, không có lời đề nghị hay máy chủ khác. Dự án chưa làm điều nào trong ba điều đó. Cột "Dự án đang làm" ghi việc dự án làm, không phải phương án đã đáp ứng; các ô "chỉ dẫn trong tài liệu này" không được đọc là cách dự án thực hiện nghĩa vụ.

### 6.4 Thành phần nào là GPL-2.0-only, "or later", GPL-3.0, LGPL

- GPL-2.0-only (theo nguồn đã đọc): `busybox`, `busybox-binsh`, `ssl_client`, `apk-tools`, `libapk`, `alpine-baselayout`, `alpine-baselayout-data`, `scanelf` (image `web`); các nhóm tệp "GPL-2" trong `apt`, `dpkg`, `util-linux`, `netbase` (mọi image Debian) và `git` (chỉ ở `migrate`, theo Dockerfile của upstream); `libpoppler126` (image `postgres`) là "GPL-2 or GPL-3", tức GPL-2.0-only hoặc GPL-3.0-only, chọn được nhánh GPL-3.0. Với nhóm tệp "only", văn bản giấy phép nêu không cho chọn bản sau.
- GPL-2.0-or-later: PostGIS (nhóm tệp chính), `libgmp10` (một phần), `git`, `mercurial`, `subversion` (một phần), `libproj25`/`libgdal39` (một phần, chưa rõ có nằm trong thư viện).
- GPL-3.0-or-later (kể cả "with Bison exception" và "with GCC-exception-3.1"): hai tệp phân tích của PostGIS, `bash`, `coreutils`, `make`, `gnupg`, `libreadline8` (nếu có), `libgfortran` trong wheel numpy (kèm ngoại lệ GCC runtime), CGAL biên dịch vào `libsfcgal2` (GPL-3.0-or-later hoặc LGPL-3.0-or-later theo tệp), nhánh GPL-3.0 của `libpoppler126`.
- LGPL: `psycopg-binary` (LGPL-3.0-only, không có "or later"), `libgeos` (2.1+), `libsfcgal` (2+), `libgmp10` (3+ một phần), `libcrypt`/libxcrypt (2.1+), `libkeyutils` (2+), `libquadmath` (2.1+), `libc6` (có nhóm LGPL-2.1+ theo `debian/copyright` của bản 2.41 bên trixie, bản bookworm `CHƯA KIỂM`).
- Không phải copyleft (đã đọc): pgvector (PostgreSQL License), `gosu` (Apache-2.0), `paho-mqtt` 2.2.0 (EPL-2.0 OR BSD-3-Clause theo metadata PyPI; có thể chọn BSD-3-Clause), `duckdb` 2.0.0 (MIT theo phân loại của wheel), `minio` 7.2.20 (Apache-2.0), `fastapi`, `uvicorn`, `python-multipart`, `opentelemetry-api`, `tensorflow`, `keras`, `Pillow` (MIT-CMU), `prisma` (Apache-2.0 theo `DEPENDENCIES.md:28,64`). `certifi` (MPL-2.0; qua `requests` của `tensorflow` ở `api`, qua `minio` ở `scanner`/`dataops`) là copyleft cấp tệp yếu, không phải GPL/LGPL; không xét thêm.

### 6.5 Dự án làm gì hôm nay, và không làm gì

Làm:

1. Công bố image trên GHCR và công bố nguồn của dự án (`opencoop-dx-os-<phiên bản>-source.tar.gz`, mọi tệp theo dõi ở thẻ) cùng gói triển khai trong bản phát hành GitHub (`scripts/package-release.sh`). Gói triển khai mang `LICENSE`, `THIRD_PARTY_NOTICES.md`, `DEPENDENCIES.md` và `LICENSES/` (`scripts/package-release.sh:21-32`, từ bản 2.0.0). Nguồn của dự án có đủ Dockerfile và tệp `requirements`/`package-lock.json`/`go.sum`, tức là công thức dựng lại từng image.
2. `DEPENDENCIES.md` liệt kê giấy phép và nơi sử dụng của PostGIS, pgvector, psycopg, ClamAV, poppler và các thư viện khác (mục 5).
3. Mục này ghi, cho từng thành phần copyleft đã xác định, nơi có mã nguồn của chính phiên bản (cột "Chỗ mã nguồn" ở 6.3; đây là ghi chép của bản kiểm kê, không phải phương án trao mã nguồn đã thực hiện theo điều khoản nào, xem đoạn sau bảng 6.3): kho gói Debian và `snapshot.debian.org`, kho gói PGDG, kho `aports`, kho upstream. Các địa chỉ nêu trong bảng 6.3 đã được gọi bằng HTTP HEAD hoặc GET ngày 2026-12-06 và trả 200 (riêng thư mục `psycopg_binary` ở thẻ 3.3.6 trả 404 nên mục này trỏ `psycopg_c`; tên nhánh phát hành của `aports` chưa kiểm).

Không làm:

1. Dự án không tự lưu bản sao mã nguồn của thành phần bên thứ ba. Mã nguồn nằm ở Debian, PGDG, Alpine và upstream; dự án không bảo đảm họ giữ bản cũ bao lâu (`snapshot.debian.org` giữ lâu dài theo mô tả của nó, PGDG và Alpine: `CHƯA KIỂM`). Với image không ghim digest và chưa có SBOM, dự án cũng chưa gọi tên được chính xác bản mã nguồn tương ứng mà mình phải trao.
2. Dự án chưa soạn lời đề nghị bằng văn bản (written offer) nào và chưa chép chỉ dẫn mã nguồn vào chính image hay vào trang mô tả của gói GHCR. Chỉ dẫn hiện chỉ có trong tài liệu này (trong kho và trong nguồn của bản phát hành). GPL-3.0 điều 6(d) nói chỉ dẫn nằm "next to the object code"; nơi đặt nhị phân là trang gói trên GHCR, và dự án chưa đặt chỉ dẫn ở đó hay trong nhãn image.
3. Image không mang văn bản giấy phép của dự án và không có thông báo bản quyền của thư viện đóng gói sẵn trong wheel (`psycopg_binary.libs`, `numpy.libs`). Image `outbox` (`FROM scratch`) không chứa văn bản giấy phép nào, kể cả của `pgx` (MIT) và của thư viện chuẩn Go; giấy phép MIT/BSD đòi giữ thông báo khi phân phối nhị phân, đây là điểm cần chủ dự án xem (ngoài phạm vi GPL/LGPL). Theo tarball gốc, image `web` không mang văn bản GPL-2.0 cho `busybox` và các gói GPL-2.0-only khác (GPL-2.0 điều 1 đòi đưa kèm bản sao giấy phép); trong image `CHƯA KIỂM`.
4. Nhãn `org.opencontainers.image.licenses` do `docker/metadata-action@v5` tạo (`release.yml:94-101`, `docker-publish.yml:71-79`) mặc định lấy giấy phép của kho, tức MIT (ví dụ trong README của action: `"org.opencontainers.image.licenses": "MIT"`); giá trị trong image đã đẩy: `CHƯA KIỂM`. Nếu đúng, nhãn nói MIT cho image chứa cả thành phần khác giấy phép.

Chưa quyết (chủ dự án quyết; không có hiệu lực): thêm lời đề nghị bằng văn bản theo GPL-2.0 điều 3(b). Theo văn bản, lời đề nghị phải đi kèm nhị phân (nằm trong image hoặc giao cùng image, không chỉ trong kho), có hiệu lực ít nhất ba năm, và hứa giao cho bất kỳ bên thứ ba nào bản sao đầy đủ, máy đọc được của mã nguồn tương ứng, thu phí không quá chi phí thực hiện việc giao. Người hứa là dự án: nếu Debian, PGDG hay Alpine không còn giữ bản đó, dự án vẫn phải giao, nên trên thực tế phải tự lưu bản sao mã nguồn của từng phiên bản đã phân phối. Lời đề nghị không thay cho GPL-3.0 điều 6(d) (6(b) chỉ dành cho sản phẩm vật lý), và LGPL-2.1 điều 4 không có phương án lời đề nghị. Cần chốt trước: (a) nơi lưu bản sao, (b) ai trả lời yêu cầu, (c) danh sách chính xác từng image (bước SBOM ở 6.7). Cho tới khi có quyết định, tài liệu này không đóng vai lời đề nghị.

Nói thẳng hiện trạng: theo các văn bản giấy phép ở 6.2, hôm nay chưa có hàng nào của bảng 6.3 mà việc trao mã nguồn được thực hiện trọn; văn bản giấy phép chưa nằm trong một số image (6.5, "Không làm" 3); phiên bản và thành phần thực của image chưa đo được. Dự án cũng không viết "tuân thủ đầy đủ" cho mục này: bảng 6.3 còn các hàng `CHƯA KIỂM` (phiên bản thật trong image, thư viện đóng gói trong wheel, tập thư viện của `libgdal39`, hệ điều hành của `node:20-alpine`).

Việc có thể làm tiếp (chưa làm; mỗi việc cần quyết định của chủ dự án và không nằm trong nhánh này): (a) thêm vào image văn bản giấy phép còn thiếu (GPL-2.0 và GPL-3.0 cho `web`, thông báo của thư viện đóng gói trong wheel, giấy phép của `outbox`), để đóng việc "văn bản giấy phép không đi cùng nhị phân"; (b) đặt chỉ dẫn mã nguồn cạnh nhị phân (nhãn image và trang gói GHCR), để GPL-3.0 điều 6(d) có chỗ dựa cho phần GPL-3.0 và "or later" nếu chủ dự án chọn bản 3; 6(d) vẫn đòi mã nguồn còn sẵn "for as long as needed" (nên cần cả phần lưu bản sao ở (c)), và chỉ dẫn không mở đường nào cho phần GPL-2.0-only: với phần đó chỉ còn lời đề nghị (c) hoặc đặt chính mã nguồn ở cùng nơi với nhị phân trên GHCR; (c) lưu bản sao mã nguồn của từng phiên bản đã phân phối và soạn lời đề nghị bằng văn bản, để có đường GPL-2.0 điều 3(b) cho phần GPL-2.0-only; (d) ghim digest của image nền và gắn SBOM image vào bản phát hành, để gọi tên được chính xác bản mã nguồn phải trao.

### 6.6 Giới hạn của bảng 6.3

Bảng 6.3 dựa trên Dockerfile trong cây và trên dữ liệu công khai của distro/PyPI/upstream đọc hôm nay. Nó không phải nội dung đã đo của image đã đẩy lên GHCR: bản `2.0.0` được dựng khi nào, từ thẻ nền nào và với chỉ mục gói PGDG/Debian nào là điều Dockerfile không ghim. Phiên bản nêu trong bảng là bản có ở nguồn lúc đọc, không phải bản bảo đảm trong image.

### 6.7 Chưa kiểm được và cách kiểm

| Chưa kiểm | Chạy gì sẽ kiểm |
|-----------|-----------------|
| Gói và phiên bản thực sự trong từng image đã đẩy, kể cả tập thư viện mà `postgresql-16-postgis-3` kéo theo (`libgdal39`...) và giấy phép từng gói | Thêm bước SBOM cho image bằng đúng Syft đã ghim ở `scripts/sbom.sh:17` (1.57.2), `bash scripts/sbom.sh <thư-mục> ghcr.io/maiychrus25/opencoop-dx-os-web:2.0.0 …` (đủ mười image): `scripts/sbom.sh:6-8,56-60` đã nhận tên image và dùng Syft 1.57.2 đã ghim (`:17`); thứ còn thiếu là `release.yml:131` gọi `bash scripts/sbom.sh dist` không kèm image, nên bản phát hành chỉ có `source.spdx.json`. Chưa đổi quy trình |
| Digest và hệ điều hành của image nền lúc dựng bản `2.0.0` (nhất là `python:3.11-slim`, `node:20-alpine`) | `docker buildx imagetools inspect ghcr.io/maiychrus25/opencoop-dx-os-<dịch vụ>:2.0.0 --format '{{json .Image}}'` (nhãn, nền tảng; chưa chạy, theo đề xuất của người rà soát) và `cat /etc/os-release` trong image; hoặc ghim digest trong Dockerfile |
| Có `/usr/share/doc/<gói>/copyright` và `/usr/share/common-licenses/` trong từng image Debian; chỗ văn bản giấy phép trong image Alpine | `docker run --rm --entrypoint sh <image> -c 'ls /usr/share/doc/*/copyright /usr/share/common-licenses'` (Debian); với Alpine đọc `/lib/apk/db/installed` và tìm thư mục `/usr/share/licenses` |
| Phiên bản và giấy phép của từng thư viện đóng gói trong `psycopg_binary.libs`, `numpy.libs` | Đọc `sboms/auditwheel.cdx.json` trong `dist-info` của image; `python -c 'import psycopg; print(psycopg.pq.version(), psycopg.pq.__build_version__)'` (chưa chạy); đối chiếu với nguồn upstream |
| Giấy phép của wheel TensorFlow và của các gói kéo theo đã giải ở bản thực tế (`pip freeze` trong image `api`) | SBOM của image `api` |
| `libreadline8` và `libgdbm6` có trong image slim của Python | `ldd` trên các `.so` trong `lib-dynload` (`readline`, `_gdbm`), hoặc SBOM |
| `git` và công cụ dựng thực sự có trong `dxos-migrate` (các câu ở 6.3, 6.8 và mục 5 viết theo Dockerfile của upstream) | `docker run --rm --entrypoint sh <image-migrate> -c 'git --version; gcc --version'` hoặc SBOM |
| Phần mở rộng `httpfs` của DuckDB (nhị phân tải lúc dựng `dataops`): giấy phép và nguồn | Trang phần mở rộng của DuckDB và kho `duckdb/duckdb-httpfs` (chưa đọc); SBOM không thấy được tệp này |
| Nhãn `org.opencontainers.image.licenses` trong image đã đẩy | `docker buildx imagetools inspect <thẻ> --format '{{json .Image}}'` (chưa chạy) |
| Giấy phép của glibc trong bookworm (tệp `debian/copyright` của `libc6` 2.36 viết dạng văn xuôi); thời gian PGDG và Alpine giữ bản cũ; tên nhánh phát hành của `aports`; tên nhánh/thẻ đúng của Dockerfile `postgres:16.14` và `buildpack-deps` năm 2025 | Đọc trang glibc ở upstream; hỏi/đọc chính sách lưu của PGDG và Alpine; đối chiếu lịch sử `docker-library/postgres` và `docker-library/buildpack-deps` |
| Có trình tải động cơ Prisma lúc dựng `migrate`; giấy phép trong `.next/standalone` của `web`; chỗ của `gosu` trong image `postgres` | SBOM image; `ls` thư mục `node_modules/.prisma` và `.next/standalone` trong image |
| Bản GCC dựng `libgfortran`/`libquadmath` trong wheel numpy; bản CGAL biên dịch vào `libsfcgal2`; giấy phép của các thư viện `libgdal39` kéo theo (`libmariadb3`, `libodbc2`, `libspatialite7`, `libgomp1`, `libarmadillo11`...) | SBOM image `api` và `postgres`; đọc `debian/copyright` từng gói nguồn |
| Giấy phép các module gián tiếp Go (`pgpassfile`, `pgservicefile`, `puddle`, `x/sync`, `x/text`), thư viện chuẩn Go, `go.sum` | Đọc giấy phép từng module ở `pkg.go.dev` hoặc kho; SBOM của image `outbox` (Syft đọc buildinfo Go) |

### 6.8 Câu đã sửa ở các mục khác vì dữ kiện mới

- Mục 5, hàng `git` của bảng copyleft: câu cũ "Chỉ trong image tùy chọn `dxos-builder`" không còn đúng. `git` cũng nằm trong image `dxos-migrate` (một trong mười image công bố) qua image nền `node:20.19.5-bookworm` = `buildpack-deps:bookworm` (mục 6.3, hàng `migrate`). Đã sửa tại chỗ.
- Mục 5, đoạn dẫn của bảng copyleft: bổ sung rằng bảng trả lời câu hỏi mã nguồn, còn nghĩa vụ phân phối image nằm ở mục 6.
- Mục 6.2, dòng "or later": câu cũ "dự án chỉ ghi nhận, không chọn trước bản nào" bị thay bằng câu nói rõ hệ quả (phương án 6(d) chỉ dùng được nếu chọn bản 3) và thêm LGPL-2.1 điều 4.
- Mục 6.1: câu cũ coi `poppler` là ngoài phạm vi: `libpoppler126` CÓ trong image `postgres`. Cột "Cách" của bảng 6.3 đổi tên thành "Dự án đang làm" vì "chỉ dẫn" bị hiểu như phương án đã thực hiện.
- Các mục 6, 7, 8 cũ thành 7, 8, 9; tham chiếu chéo "mục 6" (phông chữ) và "mục 8" (chưa kiểm được) đã đổi theo.

## 7. Mô hình AI và giọng đọc

| Tệp | Trong git? | Lấy từ đâu | Giấy phép và nguồn theo kho |
|-----|-----------|------------|------------------------------|
| `ai-models/leaf_disease_model.keras` | Không | `download-model.sh` (`BASE_URL`, dòng 14) tải từ bản phát hành `models-2026.11`, kiểm SHA-256 ở `models.sha256:1` | MIT, CuongKenn/ICTU-OpenAgri (`ai-models/ATTRIBUTION.md:5-13`, `REUSE.toml:22-26`) |
| `ai-models/class_names.txt` | Có | Sao từ ICTU-OpenAgri | MIT (như trên) |
| `ai-models/tea_leaf_model.keras` | Không | `download-model.sh`, `models.sha256:2` | MIT, OpenTea; trọng số dẫn xuất từ ba tập dữ liệu CC BY 4.0 (Kimutai và Förster; Islam; Billah và cộng sự) và trọng số ImageNet MobileNetV2 (Apache-2.0): `ai-models/ATTRIBUTION.md:28-57` |
| `ai-models/tea_class_names.txt`, `tea_class_names_vi.json`, `ai-models/tea/*` | Có | Do dự án viết | MIT (`ai-models/ATTRIBUTION.md:34`); không có ảnh huấn luyện trong kho (`ai-models/ATTRIBUTION.md:49`) |
| `piper-voices/vi_VN-vais1000-medium.onnx` | Không (chỉ `.onnx.json` có trong git) | `download-model.sh`, `models.sha256:3` | CC-BY-4.0, rhasspy/piper-voices, tập VAIS-1000 (`REUSE.toml:29-33`, `DEPENDENCIES.md:146`); thẻ mô hình ở upstream (URL ở mục 4, đọc ngày 2026-12-06) nêu giọng này "Finetuned from the U.S. English hifi_tts_92 base model" (giấy phép của tập Hi-Fi TTS chưa kiểm, xem mục 9) |
| `qwen2.5:0.5b` | Không | `ollama-init` kéo về khi chạy | Apache-2.0 theo `DEPENDENCIES.md:142` (chưa kiểm ở upstream, mục 9) |
| `ggml-small.bin`, `ggml-base.bin`, `ggml-medium.bin` | Không | `stt-init` tải từ `ggerganov/whisper.cpp` ở commit cố định | MIT theo `DEPENDENCIES.md:145` (chưa kiểm ở upstream, mục 9) |

`download-model.sh` và `download-model.ps1:8` cùng trỏ tới `https://github.com/maiychrus25/OpenCoop-DX-OS/releases/download/models-2026.11`. Mỗi tệp tải về bị xoá và script thoát lỗi
nếu SHA-256 khác `models.sha256` (`download-model.sh:39-42`).

Phông chữ Be Vietnam Pro, OFL-1.1: bốn thư mục (`apps/hub-mobile/assets/fonts`, `apps/web/src/app/fonts`, `docker/keycloak/themes/agrimarket/login/resources/fonts`,
`site/assets/fonts`) đều có tệp giấy phép (`OFL.txt` hoặc `OFL-1.1.txt`) mở đầu bằng `Copyright 2021 The Be Vietnam Pro Project Authors (https://github.com/bettergui/BeVietnamPro)` và
câu `This Font Software is licensed under the SIL Open Font License, Version 1.1.` Dòng bản quyền này khớp `OFL.txt` ở upstream (`bettergui/BeVietnamPro`, nhánh main, kiểm ngày 2026-12-06).
Trước khi sửa, `REUSE.toml:39` ghi `2019`: sai so với các tệp OFL đi kèm, nay là `2021`. `LICENSES/OFL-1.1.txt` có mặt.

Bổ sung ngày 2026-12-07: có thêm bản sao thứ năm, `miniapps/dragon-fruit/static/fonts` (ba tệp woff2 Regular, SemiBold, Bold trùng từng byte với bản trong `apps/web/src/app/fonts`, cùng `OFL.txt` mở đầu bằng cùng dòng bản quyền 2021), được `REUSE.toml` gắn OFL-1.1.

## 8. Phát hiện cần chủ dự án quyết định

1. **Tệp do `flutter create` viết (quyết định của người điều phối, chủ dự án có thể đổi).** Các tệp khuôn trong `apps/hub-mobile` được xếp BSD-3-Clause, `The Flutter Authors`, theo
   một quy tắc (mục 4): đã so với khuôn tại revision ghi ở `apps/hub-mobile/.metadata:7`; tệp dự án đã sửa thêm `OpenTea Developers`. Chưa xác minh từ kho này rằng mã sinh ra từ khuôn thuộc BSD-3-Clause
   chứ không thuộc người dùng công cụ; xếp vào BSD-3-Clause là cách giữ nguyên thông báo bản quyền của khuôn. Nếu chủ dự án quyết định ngược lại, đổi hai chú thích `REUSE.toml` và tiêu đề của 8 tệp.
2. **Chủ bản quyền không đồng nhất.** `LICENSE:3` ghi `OpenTea Developers`; `apps/staff-desktop/LICENSE`, `apps/staff-mobile/LICENSE`, `apps/tea-iot/LICENSE` ghi `Vu Dinh Dat`,
   và 135 tệp mang `SPDX-FileCopyrightText: 2026 Vu Dinh Dat`. Cùng giấy phép MIT nên không mâu thuẫn, nhưng nên có một dòng trong `DEPENDENCIES.md` hoặc `README` nói rõ.
3. **`ai-models/ATTRIBUTION.md` còn câu cũ** "Model weights are git-ignored; download via `download-model.ps1` script" (`ai-models/ATTRIBUTION.md:94`); thực tế là `download-model.sh` hoặc `.ps1`,
   cả hai kiểm SHA-256. Tệp này thuộc phạm vi tài liệu, chưa sửa.

## 9. Chưa kiểm được

- Nội dung thực của mười image đã đẩy lên GHCR, nơi chứa văn bản giấy phép trong image và thư viện đóng gói trong wheel: danh sách và lệnh kiểm ở mục 6.7.

- Giấy phép upstream của `qwen2.5:0.5b`, ba mô hình ggml và tập Hi-Fi TTS (mô hình nền của giọng Piper): chỉ biết như `DEPENDENCIES.md` ghi, chưa đối chiếu nguồn gốc (cần mở trang mô hình của từng cái).
- Hành vi của Prisma khi thư mục migration có thêm tệp `.license`: Prisma chỉ đọc `migration.sql`, nhưng chưa chạy `prisma migrate deploy` ở đây (cần một PostgreSQL); các tệp `.license` ở cạnh `migration.sql`, không đổi byte của nó.
- Các bài kiểm thử Jest của `apps/web` và việc dựng Docker, Flutter, Gradle, .NET: không chạy (không có `node_modules` và không được dựng image trên máy này). Phần đổi chỉ là dòng chú thích ở đầu tệp; đã kiểm bằng
  `bash -n` cho các script shell, `py_compile` cho hai tệp Python, `reuse lint` và toàn bộ `platform/tests` (411 đạt) cùng `platform/cli/tests` (1316 đạt, 3 bỏ qua).
- Có `espeak-ng` (GPL-3.0) trong image `rhasspy/wyoming-piper:2.5.2` hay không: kho này không nói, nên không khẳng định theo hướng nào (cần kiểm nội dung image; máy này không được chạy docker).
- `AssemblyInfo.cs` của `apps/staff-desktop` có đúng là tệp khuôn của `dotnet new wpf` hay không: xếp "theo cấu trúc, chưa so". Biểu tượng PNG và `.metadata` của `apps/hub-mobile`: chưa so với khuôn (mục 4).
- Bước CI mới chưa chạy trên GitHub Actions (kho riêng tư/không có Actions); tương đương cục bộ là lệnh ở mục 1.
- Giấy phép của các gói npm/pip/go/nuget phụ thuộc, tổng kiểm Gradle wrapper, SBOM: thuộc nhánh khác.

<!-- REUSE-IgnoreEnd -->

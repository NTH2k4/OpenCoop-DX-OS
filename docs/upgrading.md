<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

# Phát hành, nâng cấp và lùi phiên bản

Tài liệu này giữ quy trình triển khai một bản phát hành, nâng cấp một cài đặt đang chạy và lùi về bản trước. Phần giới thiệu dự án và bắt đầu nhanh nằm ở [README.md](../README.md); cách dựng môi trường phát triển nằm ở [dev-setup.md](./dev-setup.md).


- Phiên bản theo [Semantic Versioning](https://semver.org/), ghi trong [CHANGELOG.md](../CHANGELOG.md) theo [Keep a Changelog](https://keepachangelog.com/).
- Mỗi bản trên [GitHub Releases](https://github.com/maiychrus25/OpenCoop-DX-OS/releases) có ghi chú, gói và các image GHCR cùng tag `X.Y.Z`. Từ 2.0.0 có hai gói: `opencoop-dx-os-X.Y.Z-source.tar.gz` (mã nguồn, để dựng lại từ nguồn) và `opencoop-dx-os-X.Y.Z-deploy.tar.gz` (gói triển khai), cùng `SHA256SUMS` (tổng kiểm của cả hai gói và của SBOM) và `source.spdx.json` (SBOM của mã nguồn). Các bản 1.46.0 trở xuống chỉ có `opentea-dx-os-X.Y.Z.tar.gz`, tức gói triển khai:

  | Image | Ghi chú |
  | --- | --- |
  | `ghcr.io/maiychrus25/opencoop-dx-os-web` | giao diện và API |
  | `…-api` | `disease-api`, nhận diện bệnh |
  | `…-postgres` | PostgreSQL với PostGIS và pgvector |
  | `…-scanner` | kiểm dịch tệp |
  | `…-migrate` | migration cơ sở dữ liệu |
  | `…-dataops` | đường dữ liệu cảm biến |
  | `…-agent` | `dxos-agent` |
  | `…-telegram` | `dxos-telegram` |
  | `…-zalo` | `dxos-zalo` |
  | `…-outbox` | `dxos-outbox`, giao sự kiện tới n8n và web |

**Dựng demo từ bản phát hành bằng một lệnh** (từ bản clone mã nguồn, chạy image dựng sẵn; điền secret trong `docker/.env.local` trước):

```bash
make demo-up OPENTEA_VERSION=X.Y.Z DEMO_PASSWORD='<mật khẩu demo>'
```

Lệnh này tải và kiểm model, kéo image của bản `X.Y.Z`, dựng stack theo đúng thứ tự bên dưới, seed dữ liệu mẫu nếu database còn trống, chuẩn bị năm tài khoản demo và nạp câu chuyện demo của HTX Tân Cương. Từ v1.29.0 lệnh còn cài `shrimp-farm` cho HTX tôm mẫu ST (`make demo-seed-shrimp`); broker cần một mục `ST:<mật khẩu>` trong `DXOS_MQTT_DEVICES` của `docker/.env.local` (tệp mẫu đã có), nếu thiếu thì bước số đo MQTT bị bỏ qua kèm hướng dẫn (sau khi thêm mục, chạy lại `make demo-up OPENTEA_VERSION=<cùng phiên bản>`; không dùng `make up-sensors` trên bản phát hành vì nó dùng tệp compose phát triển) và `make demo-up` vẫn hoàn tất.

## Triển khai một bản phát hành

Tải `opencoop-dx-os-X.Y.Z-deploy.tar.gz` và `SHA256SUMS` từ trang bản phát hành, kiểm tổng kiểm rồi giải nén:

```bash
sha256sum -c --ignore-missing SHA256SUMS   # macOS: shasum -a 256 -c --ignore-missing SHA256SUMS; chỉ kiểm tệp bạn đã tải
tar -xzf opencoop-dx-os-X.Y.Z-deploy.tar.gz && cd opencoop-dx-os-X.Y.Z-deploy
cp .env.example .env.local && cp docker/.env.local.example docker/.env.local   # rồi điền secret production
bash download-model.sh                     # model không nằm trong gói: tải từ bản models-2026.11, kiểm SHA-256
export OPENTEA_VERSION=X.Y.Z
COMPOSE="docker compose --env-file docker/.env.local -f docker/docker-compose.yml -f docker/docker-compose.release.yml"
$COMPOSE pull web disease-api postgres migrate dxos-scanner dxos-ingest dxos-lifecycle dxos-outbox dxos-agent dxos-telegram dxos-zalo
$COMPOSE up -d --wait postgres
$COMPOSE run --rm platform-init
$COMPOSE --profile tools run --rm migrate
$COMPOSE run --rm platform-init          # lần hai: gắn trigger kiểm toán vào các bảng vừa migrate
$COMPOSE up -d --no-build
$COMPOSE --profile tools run --rm ollama-init   # kéo mô hình, cần mạng ra ngoài
```

> [!WARNING]
> Trước khi triển khai, đặt `KEYCLOAK_CLIENT_SECRET` (dài, ngẫu nhiên, khác giá trị mẫu: Keycloak từ chối khởi động nếu còn trống hoặc giá trị mẫu) và `AUTH_URL` (URL công khai của web, không có dấu `/` ở cuối: `realm-production.py` ghép `${AUTH_URL}/*` làm redirect URI nên dấu `/` thừa làm callback không khớp) trong `docker/.env.local`. Realm của bản phát hành không có người dùng nào, nên sau lần khởi động đầu hãy tạo `platform_admin` đầu tiên bằng `kcadm` ngay trong container Keycloak (cách này không phụ thuộc tên miền hay reverse proxy, và là cách duy nhất khi dùng `docker-compose.public.yml`: tệp đó đặt `KC_HOSTNAME_ADMIN_URL` về URL công khai, nơi proxy chặn `/admin`, nên đường hầm SSH tới cổng 8080 nhiều khả năng không vào được trang quản trị; chưa chạy thử). Chạy từ thư mục của gói, với `COMPOSE` như khối C bên dưới:

```bash
$COMPOSE exec keycloak sh -c '/opt/keycloak/bin/kcadm.sh config credentials --server http://localhost:8080 --realm master --user "$KEYCLOAK_ADMIN"'   # hỏi mật khẩu admin Keycloak
$COMPOSE exec keycloak /opt/keycloak/bin/kcadm.sh create users -r agrimarket -s username=<tên đăng nhập> -s enabled=true
$COMPOSE exec keycloak /opt/keycloak/bin/kcadm.sh set-password -r agrimarket --username <tên đăng nhập>   # hỏi mật khẩu mới, không đưa mật khẩu vào dòng lệnh
$COMPOSE exec keycloak /opt/keycloak/bin/kcadm.sh add-roles -r agrimarket --uusername <tên đăng nhập> --rolename platform_admin
```

Các lệnh giống [docs/dev-setup.md](./dev-setup.md#tài-khoản-quản-trị-nền-tảng-và-totp-keycloak). Workflow Release Acceptance chạy đúng các lệnh này trên stack phát hành dựng từ image của CI rồi đăng nhập web bằng tài khoản vừa tạo; trên máy của bạn vẫn nên đăng nhập thử ngay sau đó. Từ 2.0.0, trên cài mới (realm được nhập ở lần khởi động đầu), `platform_admin`, `manager` và `accountant` bắt buộc dùng TOTP khi đăng nhập (`farmer` và `officer` tuỳ chọn): ở lần đăng nhập đầu, Keycloak tự mở `CONFIGURE_TOTP` để thiết lập ứng dụng xác thực. Bản 1.46.0 chưa có luồng này, và một cài đang chạy được nâng cấp giữ realm cũ nên không tự đổi: ở đó TOTP vẫn tuỳ chọn cho tới khi luồng được áp bằng tay vào realm. Khi người dùng thật mất thiết bị xác thực: trước hết xác minh đúng người qua một kênh khác, rồi đặt lại TOTP bằng ba bước dưới đây (với `COMPOSE` và sau khi chạy `kcadm.sh config credentials` ở trên). Với ba vai bắt buộc, lần đăng nhập kế tiếp Keycloak tự mở lại `CONFIGURE_TOTP`; với `farmer` và `officer`, xoá thông tin xác thực `otp` là bỏ luôn lớp thứ hai của tài khoản đó. Sau bước ba, kết thúc các phiên đang mở của người dùng (`kcadm.sh create users/<user-id>/logout -r agrimarket -s realm=agrimarket -s user=<user-id>`) và đặt lại mật khẩu nếu thiết bị mất có lưu mật khẩu:

```bash
$COMPOSE exec keycloak /opt/keycloak/bin/kcadm.sh get users -r agrimarket -q username=<username> -q exact=true --fields id,username
$COMPOSE exec keycloak /opt/keycloak/bin/kcadm.sh get users/<user-id>/credentials -r agrimarket --fields id,type,userLabel
$COMPOSE exec keycloak /opt/keycloak/bin/kcadm.sh delete users/<user-id>/credentials/<otp-credential-id> -r agrimarket
```

Chỉ khi stack không có `docker-compose.public.yml` mới có thể thay bằng trang quản trị Keycloak (`KEYCLOAK_ADMIN`, cổng 8080): realm `agrimarket`, Users, Add user, Credentials, Set password (tắt Temporary), Role mapping, gán vai realm `platform_admin`. Tài khoản đó tạo từng HTX và quản lý đầu tiên của HTX trong khu quản trị nền tảng của web (`/platform`). HTX mới tạo chưa bật gói ngành nào: tích "Gói chè (tea-core)" ở cột "Gói ngành" của HTX trồng chè, nếu không các trang của gói chè chuyển về trang tổng quan và các API về lô trả 403 `PACK_NOT_ENABLED`. Trang truy xuất công khai `/q/<mã lô>` không phụ thuộc gói. Đặt `HASURA_GRAPHQL_ADMIN_SECRET` mạnh trong `docker/.env.local`: Hasura từ chối khởi động nếu còn giá trị rỗng hoặc `change_me*`. Đổi `MINIO_ACCESS_KEY` và `MINIO_SECRET_KEY` (SeaweedFS từ chối khởi động nếu còn placeholder; cổng 9000 mở ra ngoài). Đổi `KEYCLOAK_ADMIN_PASSWORD` (cổng 8080 mở ra ngoài). Đặt `DXOS_MQTT_DEVICES` và `DXOS_MQTT_INGEST_PASSWORD`: broker không khởi động khi mật khẩu còn bắt đầu bằng `change_me`.

**Chạy trên máy chủ công khai sau reverse proxy** (nginx, Caddy giữ HTTPS): thêm `-f docker/docker-compose.public.yml` vào `COMPOSE`. Tệp này ghim mọi cổng của stack vào `127.0.0.1` (cổng Docker đi vòng qua tường lửa của máy) và lấy URL công khai của Keycloak từ `KC_PUBLIC_URL`. Trong `docker/.env.local` đặt thêm `AUTH_URL`, `KC_PUBLIC_ISSUER`, `KC_PUBLIC_URL` và `MINIO_PUBLIC_ENDPOINT` theo tên miền của web, Keycloak và S3; proxy chuyển `X-Forwarded-Proto/Host/For` và chặn `/admin` của Keycloak.

> [!IMPORTANT]
> Thứ tự khởi động là bắt buộc: postgres, platform-init, migrate, platform-init lần hai, các dịch vụ còn lại. Hasura chỉ nạp metadata lúc khởi động, nên sau khi nâng cấp hãy `restart hasura apisix`. Production chỉ chạy image dựng sẵn (`--no-build`). Đặt `OPENTEA_VERSION` về bản cũ và chạy lại `up -d --no-build` chỉ lùi được giữa hai bản không chuyển bảng sang schema khác; để lùi từ v1.30.0 (tám bảng lõi sang `core`) hoặc v1.31.0 (hai mươi tám bảng chè sang `app_tea`) làm theo mục "Lùi về bản trước" bên dưới. Migration không tự đảo: sao lưu database trước khi nâng cấp.

Từ 2.1.0 gói triển khai có thêm `dxos` và `miniapps/`: từ thư mục của gói, `./dxos validate miniapps/<app>` kiểm một mini-app (dựng `dxos-cli` từ `platform/cli` của gói, cần Docker và mạng cho pip). `./dxos install` dựng ảnh mini-app từ thư mục của nó nhưng chưa được chạy thử trên stack phát hành: `./dxos` không đọc `--env-file`, nên cần `POSTGRES_PASSWORD` trong môi trường, và apisix phải khởi động với `DXOS_GATEWAY_FILE`, không thì `./dxos` dừng với thông báo về cổng API. Gói 2.1.0 trở xuống không có `./dxos`.

Ghi chú nâng cấp từng bản nằm trong mục "Upgrade notes" của CHANGELOG.

## Nâng cấp một cài đặt đang chạy

Có ba loại cài đặt; chọn khối đúng với cách bạn đã dựng stack. Mọi lệnh chạy từ thư mục ghi ở dòng đầu khối. Ghi chú riêng của từng bản (ví dụ v1.30.0: tám bảng lõi chuyển sang schema `core`; v1.31.0: hai mươi tám bảng chè chuyển sang schema `app_tea`; cả hai: web cũ không được chạy khi migrate; v1.32.0: dịch vụ lõi mới `dxos-outbox` và nhập lại workflow `mattermost-push`; v1.33.0: các trang đọc lõi qua Hasura nên Hasura phải chạy, không có migration; v1.34.0: năm cột và một chỉ mục mới của `platform.agent_proposals` do lượt init của `make platform-up` / `make demo-up` thêm, không có bước thủ công; v1.35.0: bảng `telemetry.alert_state` do cùng lượt init thêm, và app `shrimp-farm` đã cài chỉ lên 0.2.0 khi chạy `./dxos upgrade miniapps/shrimp-farm`; v1.36.0: hai cột nullable của `platform.assistant_requests` do lượt init của `09-telegram.sql` thêm, nên lượt init phải chạy trước khi web mới khởi động, và `shrimp-farm` 0.3.0 cũng chỉ lên khi chạy `./dxos upgrade miniapps/shrimp-farm` (cần `./dxos apps actor enable` nếu chưa bật, không thì mọi hành động và kiểm của app trả 503 `POLICY_CHECK_UNAVAILABLE`); v1.37.0: các bảng và cột của Zalo hai chiều do lượt init của `09-telegram.sql` và `10-zalo.sql` thêm, nên lượt init phải chạy trước khi web mới khởi động, rồi `make gateway-sync` và khởi động lại `apisix` để nạp route công khai `zalo-webhook`; nhận tin từ Zalo vẫn đóng cho tới khi có người đọc tài liệu chính thức của Zalo; v1.38.0: giao diện Trung tâm duyệt v2, không migration và không dịch vụ mới; metadata Hasura đổi (vai `accountant` đọc hộ gia đình) nên `restart hasura apisix`, và các app `shrimp-farm` 0.7.0, `coop-finance`, `coop-ledger` chỉ có khi bạn cài hoặc chạy `./dxos upgrade`; v1.39.0: trang Nông hộ dùng chung cho mọi HTX, không migration và không dịch vụ mới, chỉ cần web mới; v1.40.0: gói pip `dxos-cli` cho người viết plugin, không migration, không dịch vụ mới và không đổi metadata Hasura; v1.41.0: plugin `lychee-orchard` và HTX mẫu `LN`, không migration của lõi, không dịch vụ mới; plugin không cài mặc định, chỉ cài khi bạn chạy `./dxos install miniapps/lychee-orchard --htx LN` hoặc `make demo-seed-lychee`; v1.42.0: plugin `rice-coop` và HTX mẫu `MX`, không migration của lõi, không dịch vụ mới; plugin không cài mặc định, chỉ cài khi bạn chạy `./dxos install miniapps/rice-coop --htx MX` hoặc `make demo-seed-rice`; v1.43.0: tư vấn khách hàng bằng AI qua Telegram, các bảng và cột mới (`platform.care_requests`, `platform.workflow_core_runs`, cột mới của `platform.chat_sessions`) do lượt init của `08-agent.sql` thêm, nên `make platform-up` phải chạy trước khi web mới khởi động; tư vấn tắt cho tới khi trưởng HTX bật ở trang cài đặt AI, và `tea-shop` 0.5.0 (danh mục, nút tư vấn, 5 workflow cần n8n: `make up-workflow`) chỉ lên khi chạy `./dxos upgrade miniapps/tea-shop`; v1.43.1: không đổi cơ sở dữ liệu, quản trị nền tảng chọn nhà cung cấp cho "Tư vấn khách hàng (A13)" ở trang AI của từng HTX, mặc định là Ollama; v1.44.0: đặt `DXOS_OUTBOX_SECRET` trong `docker/.env.local` trước `make platform-up && make web-up`, rồi `./dxos upgrade` `dragon-fruit`, `coop-finance`, `coop-ledger` và khai báo lịch vụ trong Sổ cái; v1.46.0: làm mục "Từ 1.45.x lên 1.46.0" bên dưới TRƯỚC khi chạy một khối (đặt `KEYCLOAK_CLIENT_SECRET` và `AUTH_URL`, đổi secret của `nextjs-web`); v1.45.0: thêm bảng `platform.staff_tasks` và cột `platform.chat_sessions.handoff_reason` do lượt init của `08-agent.sql` hoặc `migrate` thêm, nên `make platform-up` phải chạy trước khi web mới khởi động, rồi `./dxos upgrade` năm plugin `dragon-fruit`, `shrimp-farm`, `lychee-orchard`, `rice-coop`, `coop-ledger` nếu đã cài) nằm ở mục "Upgrade notes" của bản đó trong [CHANGELOG.md](../CHANGELOG.md). Sao lưu cơ sở dữ liệu trước khi nâng cấp: migration không tự đảo.

Nhận biết loại cài đặt (chọn sai khối sẽ tạo lại container từ tệp compose khác, ví dụ khối A trên cài đặt B): `docker inspect -f '{{.Config.Image}}' opentea-web`. Kết quả là `docker-web` (image dựng tại máy từ mã nguồn; phần trước `-web` là tên project compose, mặc định `docker`): loại A. Kết quả là `ghcr.io/maiychrus25/opencoop-dx-os-web:X.Y.Z` (image dựng sẵn; phần trước `-web` khác nếu bạn đặt `OPENTEA_IMAGE_PREFIX`): loại B nếu stack được dựng từ bản clone mã nguồn (thư mục có `Makefile`), loại C nếu được dựng từ thư mục gói `opencoop-dx-os-X.Y.Z-deploy` (`opentea-dx-os-X.Y.Z` với bản 1.46.0 trở xuống; không có `Makefile`).

**A. Bản clone mã nguồn, image dựng từ mã nguồn** (`make platform-up`, `make web-up`):

```bash
# thư mục gốc của bản clone, đã checkout bản mới (ví dụ git checkout v2.1.1)
make web-stop        # chỉ dừng web; web cũ không được chạy khi migrate
make platform-up     # init, migrate, init; khởi động lại hasura, apisix và n8n nếu chúng đã chạy từ trước
make web-up          # dựng image web từ mã nguồn mới, khởi động web và disease-api
make stop-extras     # chỉ khi bạn giữ các dịch vụ tuỳ chọn ở trạng thái tắt (platform-up đã bật chúng)
```

**B. Bản clone mã nguồn, image dựng sẵn** (`make demo-up OPENTEA_VERSION=...`, dùng `docker/.env.local` và tệp `docker-compose.release.yml`). Từ 1.46.0 khối B chỉ dành cho stack demo: `make demo-up` luôn thêm `docker/docker-compose.demo.yml` (realm demo, bỏ kiểm tra secret) và tạo lại các tài khoản demo TC; một cài đặt thật từ bản clone dùng các lệnh `$COMPOSE` của khối C, bắt đầu từ dòng `export OPENTEA_VERSION=...` (bỏ `tar`, `cd`, `OLD=` và hai lệnh `cp`: bản clone đã có `docker/.env.local` của bạn) và chạy từ thư mục gốc của bản clone:

```bash
# thư mục gốc của bản clone, đã checkout bản mới
make web-stop
make demo-up OPENTEA_VERSION=2.1.1   # kéo image, migrate, tạo lại dịch vụ có image mới, khởi động lại hasura, apisix và n8n đã chạy từ trước; chạy lại cả phần seed demo
make stop-extras                      # chỉ khi bạn giữ các dịch vụ tuỳ chọn ở trạng thái tắt
```

**C. Gói phát hành** (`opencoop-dx-os-X.Y.Z-deploy.tar.gz`: không có Makefile; mỗi bản giải nén vào thư mục riêng, cùng một project compose `docker` nên volume dùng chung):

```bash
# giải nén gói mới cạnh gói cũ rồi vào thư mục của nó
tar -xzf opencoop-dx-os-2.1.1-deploy.tar.gz && cd opencoop-dx-os-2.1.1-deploy
OLD=../opentea-dx-os-1.42.0            # thư mục của bản đang chạy (1.46.x, 1.45.x, 1.44.x, 1.43.x, 1.42.x, 1.41.x, 1.40.x, 1.39.x, 1.38.x, 1.37.x, 1.36.x, 1.35.x, 1.34.x, 1.33.x, 1.32.x, 1.31.x, 1.30.x hoặc 1.29.x)
cp "$OLD/docker/.env.local" docker/.env.local   # secret mà compose đọc (--env-file và env_file); giữ nguyên tệp cũ, không bao giờ bắt đầu từ tệp .example khi nâng cấp
cp "$OLD/.env.local" .env.local                 # không tệp compose nào đọc tệp này; chỉ để giữ bản của gói cũ, bỏ qua nếu gói cũ không có
bash download-model.sh                 # model không nằm trong gói
export OPENTEA_VERSION=2.1.1
COMPOSE="docker compose --env-file docker/.env.local -f docker/docker-compose.yml -f docker/docker-compose.release.yml"
$COMPOSE --profile workflow stop web n8n   # web cũ không được chạy khi migrate
$COMPOSE pull web disease-api postgres migrate dxos-scanner dxos-ingest dxos-lifecycle dxos-outbox dxos-agent dxos-telegram dxos-zalo
$COMPOSE up -d --wait postgres
$COMPOSE run --rm platform-init
$COMPOSE --profile tools run --rm migrate
$COMPOSE run --rm platform-init
$COMPOSE up -d --no-build              # khởi động mọi dịch vụ không có profile; n8n thuộc profile `workflow` nên không được bật lại (xem ghi chú dưới khối)
$COMPOSE restart hasura apisix         # Hasura chỉ nạp metadata lúc khởi động; nếu container không bị tạo lại, nó còn giữ metadata cũ
```

Nếu bạn giữ dịch vụ tuỳ chọn ở trạng thái tắt, dừng lại bằng `$COMPOSE stop <tên dịch vụ>` sau bước `up -d`.

**Ghi chú về n8n (khối C, từ bản có profile `workflow`):** gói phát hành không có Makefile, nên không có `make up-workflow`. Nếu bạn đang chạy n8n, nó đã bị dừng ở đầu khối và `up -d` ở trên không bật lại. Bật lại bằng `$COMPOSE --profile workflow up -d n8n` (nếu cần đăng ký nơi nhận sự kiện của n8n thì làm theo mục "Lùi về bản trước" bên dưới, phần `events subscribe`). Khối A và B dùng `make`: n8n đang chạy thì được khởi động lại sau migrate, đang tắt thì để nguyên.

## Từ 2.1.0 lên 2.1.1

Không có migration, không có biến mới, không image nào đổi hành vi: 2.1.1 chỉ đổi những gì kho mã theo dõi. Dùng nguyên khối A, B hoặc C ở trên với `OPENTEA_VERSION=2.1.1`.

- Ai dựng `apps/staff-mobile` từ mã nguồn: kho không còn `gradlew`, `gradlew.bat` và `gradle-wrapper.jar`. Cài Gradle 9.9.0 rồi chạy `gradle wrapper` một lần trong thư mục đó (`apps/staff-mobile/README.md`, "Build from source").
- Ai dựng bản iOS của `apps/hub-mobile`: kho không còn thư mục `ios/`; cách tạo lại ở `apps/hub-mobile/README.md`, mục "Bản iOS".

Lùi về 2.1.0: đặt lại `OPENTEA_VERSION=2.1.0` và chạy lại khối đã dùng; không có gì trong database phải đảo.

## Từ 2.0.1 lên 2.1.0

Không có migration (so với thẻ `v2.0.1`, `apps/web/prisma/migrations` không đổi). Dùng nguyên khối A, B hoặc C ở trên với `OPENTEA_VERSION=2.1.0`. Không bắt buộc đổi cấu hình: mọi biến mới đều có giá trị mặc định bằng hành vi của 2.0.1.

- Biến mới, tuỳ chọn: `KEYCLOAK_REALM` (mặc định `agrimarket`) và `MINIO_PRIVATE_BUCKET_NAME` (mặc định `agrimarket-private`) của web; `ZALO_MEDIA_HOSTS` của `dxos-zalo` (mặc định rỗng: từ chối mọi ảnh như trước); `DXOS_CORE_INTERNAL_URL` của tám mini-app Python (mặc định `http://apisix:9081`). Chỉ đặt `KEYCLOAK_REALM` thì chưa đủ để đổi tên realm: các URL realm trong tệp compose và tệp nhập realm vẫn ghi `agrimarket`.
- `docker/docker-compose.yml` thêm một dòng môi trường cho `dxos-zalo` (`ZALO_MEDIA_HOSTS`); không dịch vụ, cổng hay volume nào đổi.
- `GET /api/debug/session` trả 404 trong bản dựng production (trước đây trả phiên của người gọi). Bản dev không đổi.
- Gói triển khai có thêm `dxos`, `miniapps/` và `apps/web/package.json` (xem đoạn "Từ 2.1.0 gói triển khai" ở trên).

Lùi về 2.0.1: đặt lại `OPENTEA_VERSION=2.0.1` và chạy lại khối đã dùng; không có gì trong database phải đảo.

## Từ 2.0.0 lên 2.0.1

Không có migration, không đổi tệp compose, không đổi cấu hình hay biến môi trường (so với thẻ `v2.0.0`, `apps/web/prisma/migrations` và `docker/docker-compose*.yml` không đổi). Dùng nguyên khối A, B hoặc C ở trên với `OPENTEA_VERSION=2.0.1`; 2.0.1 không thay đổi image nào đã công bố dưới 2.0.0. Điểm khác duy nhất: mỗi image mang thông báo thành phần bên thứ ba và văn bản giấy phép GNU tại `/usr/share/doc/opencoop-dx-os/`, và bản phát hành đính thêm SBOM của từng image (xem `[2.0.1]` ở [CHANGELOG.md](../CHANGELOG.md)).

## Từ 1.46.x lên 2.0.0

Các khối nâng cấp ở trên vẫn dùng nguyên (khối C: giải nén `opencoop-dx-os-2.0.0-deploy.tar.gz`; thư mục của gói cũ vẫn là `opentea-dx-os-<số phiên bản>`). Việc cần làm sau khi nâng cấp (n8n không tự bật lại ở khối C, mã dùng một lần chỉ áp cho cài mới, công tắc `DXOS_EXTERNAL_LLM`, đổi cách tải tệp lên, các migration mới) nằm trong "Upgrade notes" của `[2.0.0]` ở [CHANGELOG.md](../CHANGELOG.md). Từ 1.45.x trở xuống, làm thêm mục dưới đây trước.

## Từ 1.45.x lên 1.46.0 (bảo mật)

Bản 1.46.0 không đổi lược đồ cơ sở dữ liệu; các khối nâng cấp ở trên vẫn dùng nguyên. Có ba việc phải làm với Keycloak, đều ghi chi tiết (kèm giá trị từng cài đặt) trong "Upgrade notes" của `[1.46.0]` ở [CHANGELOG.md](../CHANGELOG.md):

1. **Đặt `KEYCLOAK_CLIENT_SECRET` và `AUTH_URL` trong `docker/.env.local` trước khi kéo bản mới.** Thiếu một trong hai, mọi lệnh `docker compose` có tệp release dừng với thông báo `Set ... in docker/.env.local`. Giá trị mẫu của `KEYCLOAK_CLIENT_SECRET` (dòng 14 của `docker/.env.local.example`) bị từ chối: Keycloak không khởi động (`Refusing to start: set a long random KEYCLOAK_CLIENT_SECRET`). Nếu Keycloak đã từ chối khởi động (container lặp lại vì `restart: always`): đặt tạm một giá trị dài, ngẫu nhiên vào `KEYCLOAK_CLIENT_SECRET`, tạo lại `keycloak`, vào trang quản trị, đổi secret của `nextjs-web` rồi đặt giá trị đó vào `docker/.env.local`. Stack demo thì dùng `make demo-up` (gói phát hành: thêm `-f docker/docker-compose.demo.yml` sau `docker-compose.release.yml` trong `COMPOSE`); lệnh này giữ realm demo và chỉ dành cho stack demo. Realm demo cố định secret của `nextjs-web` trong tệp realm (không phải chỗ giữ chỗ), nên một stack demo dựng mới phải để `KEYCLOAK_CLIENT_SECRET` đúng giá trị mẫu của `docker/.env.local.example`; muốn dùng giá trị khác thì cũng phải đổi secret đó trong trang quản trị Keycloak.
2. **Cài đặt có sẵn giữ realm cũ** (Keycloak chỉ nhập realm ở lần khởi động đầu). Trong trang quản trị Keycloak, realm `agrimarket`: đổi secret của client `nextjs-web` (Clients, `nextjs-web`, Credentials, Regenerate) và đặt cùng giá trị vào `KEYCLOAK_CLIENT_SECRET`, rồi tạo lại `web` (`make web-up` ở khối A, `make demo-up` ở khối B, `$COMPOSE up -d --no-build web` ở khối C); trước khi xoá người dùng demo hãy tạo `platform_admin` thật (xem mục "Triển khai một bản phát hành" ở đầu tài liệu này), nếu không không ai vào được khu quản trị nền tảng; xoá hoặc vô hiệu hoá các người dùng demo ở stack không phải demo; bật chống dò mật khẩu, chính sách mật khẩu và ghi sự kiện đăng nhập.
3. **Chạy `platform-init`** như các khối trên (đã có trong cả ba khối): lần chạy đầu thay hàm `audit.capture_row()`, từ đó sự kiện kiểm toán mới của `households` không còn lưu số điện thoại, địa chỉ và tài khoản ngân hàng. Các dòng đã ghi trước đó giữ nguyên (sổ kiểm toán chỉ ghi thêm, có chuỗi băm).

Ngoài ra: tài khoản nông dân đang có mã PIN dễ đoán vẫn đăng nhập được, quy tắc chỉ áp cho đăng ký và lời mời mới; lô chưa xuất QR trả trang "không tìm thấy" ở `/q/<mã lô>` cho tới khi được xuất QR; mô hình AI ngoài không có giá trong `PRICES_PER_MTOK` chỉ chạy cho HTX không đặt ngân sách tháng, HTX có ngân sách thì agent dùng mô hình nội bộ (thêm dòng giá, hoặc để trống ô ngân sách ở trang AI của HTX trong khu quản trị nền tảng).

## Lùi về bản trước

Ghi chú lùi từ 2.0.0 về 1.46.0 nằm ở "Upgrade notes" của `[2.0.0]` trong [CHANGELOG.md](../CHANGELOG.md).

Ảnh container của các bản có trên GHCR từ 1.27.0 trở lên; đích lùi thấp hơn 1.27.0 không kéo được ảnh (mọi đích nêu trong mục này, từ 1.46.x xuống 1.29.x, đều từ 1.27.0 trở lên).

Từ 1.46.0 về 1.45.x chỉ đổi image hoặc mã nguồn, không đổi cơ sở dữ liệu; đặt `PREV=1.45.0` ở khối dưới. Phần đã làm tay trong Keycloak vẫn còn: realm giữ secret mới của `nextjs-web`, nên bản 1.45.x phải đọc cùng giá trị đó. Ở khối C, chép `KEYCLOAK_CLIENT_SECRET` mới vào `docker/.env.local` của thư mục 1.45.x trước khi lùi (khối C dùng tệp đó và README bảo giữ nguyên nó): web 1.45.x còn giá trị cũ thì không đăng nhập được ai; các cài đặt chống dò mật khẩu, chính sách mật khẩu và ghi sự kiện cũng ở lại, 1.45.x không phụ thuộc vào chúng. Hàm kiểm toán: cả ba khối (A, B và C) chạy `platform-init` của 1.45.x (ở khối C, `up -d` tạo và khởi động lại nó) nên đặt lại hàm `audit.capture_row()` cũ, từ đó sự kiện kiểm toán mới của `households` lại lưu số điện thoại, địa chỉ và tài khoản ngân hàng; các dòng kiểm toán đã che không khôi phục được. Bản 1.45.x khởi động Keycloak bằng `start-dev` với realm demo, và cơ sở dữ liệu có sẵn bỏ qua tệp nhập đó. Lô chưa xuất QR hiện lại ở `/q/<mã lô>` khi về 1.45.x.

Từ 1.45.0 về 1.44.x không cần script: 1.45.0 chỉ thêm bảng `platform.staff_tasks` (cùng trigger và hai chỉ mục của nó) và cột `platform.chat_sessions.handoff_reason` mà 1.44.x bỏ qua, không thêm dịch vụ, không đổi metadata Hasura; chúng nằm yên và không ai đọc. Hệ quả: 1.44.x không có trang "Việc của tôi", nên các việc đã giao trong bảng mới không hiện ở đó. Trước khi lùi, hãy duyệt hoặc từ chối mọi đề xuất `staff.task.create` đang mở, vì schema của 1.44.x từ chối payload của 1.45.0. Khi nâng cấp: việc khiếu nại đã bấm "Xong" mà phiên chat vẫn `handed_off` sẽ được đề xuất lại sau 24 giờ (tối đa 7 ngày), đóng phiên chat để dừng; đề xuất mà web cũ (chạy với `DXOS_LABS=1`) gửi cho app nhân viên giữa `migrate` và lúc web mới khởi động không có dòng việc, nên hãy quyết lại các đề xuất đó sau khi nâng cấp hoặc chạy lại lệnh. Nếu bạn đã nâng năm plugin `dragon-fruit` (0.3.0), `shrimp-farm` (0.8.0), `lychee-orchard` (0.2.0), `rice-coop` (0.2.0), `coop-ledger` (0.3.0), không có đường lùi: chúng đòi `requires.core >=1.45.0` nên lõi 1.44.x từ chối chúng; giữ lõi ở 1.45.0 hoặc gỡ chúng trước bằng `./dxos remove <app>` từ bản clone 1.45.0 (thêm `--purge` nếu chấp nhận mất dữ liệu của app). Nếu bạn không muốn bảng và cột mới, `DROP TABLE platform.staff_tasks; ALTER TABLE platform.chat_sessions DROP COLUMN handoff_reason;` an toàn sau khi đã lùi lõi. Từ 1.44.0 về 1.43.x không cần SQL cho lõi, nhưng không lùi ba app `dragon-fruit`, `coop-finance`, `coop-ledger` về 0.1.x khi đã có dữ liệu mới (migration không tự đảo). Từ 1.43.1 về 1.43.0 chỉ đổi image hoặc mã nguồn, không đổi cơ sở dữ liệu. Từ 1.43.0 về 1.42.x không cần script: 1.43.0 chỉ thêm bảng và cột mà 1.42.x bỏ qua (`platform.care_requests`, `platform.workflow_core_runs`, các cột `assigned_to`, `handed_off_at`, `summary_parts`, `last_customer_at`, `idle_notified_at`, `care_opt_out` và `entered_at` của `platform.chat_sessions`) và chỉ mục của chúng, không thêm dịch vụ, không đổi metadata Hasura; chúng nằm yên và không ai đọc. Việc duy nhất: nếu bạn đã nâng `tea-shop` lên 0.5.0, đưa nó về 0.4.1 để gỡ 5 workflow chăm sóc (chúng gọi `/workflow-core/...` mà lõi 1.42.x không có), bằng cách chạy `./dxos upgrade miniapps/tea-shop` từ bản clone hoặc gói 1.42.0 (loại A và B; migration của 0.5.0 không tự đảo, bảng của app nằm yên); sau đó đặt `PREV=1.42.0` ở khối dưới (lùi xa hơn thì chạy cùng lệnh từ bản clone hoặc gói của bản đích, trước khi đặt `PREV`). Từ 1.42.0 về 1.41.0 không cần script: 1.42.0 không đổi cơ sở dữ liệu của lõi, không thêm dịch vụ, không đổi metadata Hasura và không đổi tệp init; chỉ thêm plugin `rice-coop` (không cài mặc định) và dữ liệu demo `MX`. Nếu bạn đã cài plugin, gỡ nó trước khi lùi, từ bản clone 1.42.0 (loại A và B): `./dxos remove rice-coop --purge` xoá app, route và schema `app_rice_coop`, còn lịch sử kiểm toán và `core.outbox` giữ nguyên; bỏ `--purge` nếu muốn giữ dữ liệu của app. Hàng của HTX `MX`, ba hộ và ba tài khoản Keycloak `manager_mx`, `officer_mx`, `farmer_mx` nằm yên và vô hại với 1.41.x. Đặt `PREV=1.41.0` ở khối dưới. Từ 1.41.0 về 1.40.0 không cần script: 1.41.0 không đổi cơ sở dữ liệu của lõi, không thêm dịch vụ, không đổi metadata Hasura và không đổi tệp init; chỉ thêm plugin `lychee-orchard` (không cài mặc định) và dữ liệu demo `LN`. Nếu bạn đã cài plugin, gỡ nó trước khi lùi, từ bản clone 1.41.0 (loại A và B): `./dxos remove lychee-orchard --purge` xoá app, route và schema `app_lychee_orchard`, còn lịch sử kiểm toán và `core.outbox` giữ nguyên; bỏ `--purge` nếu muốn giữ dữ liệu của app. Hàng của HTX `LN`, ba hộ và ba tài khoản Keycloak `manager_ln`, `officer_ln`, `farmer_ln` nằm yên và vô hại với 1.40.x. Đặt `PREV=1.40.0` ở khối dưới. Từ 1.40.0 về 1.39.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): 1.40.0 không đổi cơ sở dữ liệu, không thêm dịch vụ và không đổi metadata Hasura; gói pip `dxos-cli` nằm ngoài mọi image nên không có gì để hoàn tác trên stack (người viết plugin đã cài nó thì gỡ hoặc giữ tuỳ ý, bash `./dxos` không đổi). Đặt `PREV=1.39.0` ở khối dưới. Từ 1.39.0 về 1.38.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): 1.39.0 không đổi cơ sở dữ liệu, không thêm dịch vụ và không đổi metadata Hasura; chỉ có mã web (trang Nông hộ của mọi HTX, vai `manager` tạo hộ, `accountant` không còn sửa hộ). Đặt `PREV=1.38.0` ở khối dưới. Từ 1.38.0 về 1.37.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): 1.38.0 không thêm bảng hay cột của lõi; chỉ có metadata Hasura (quyền đọc của `accountant`, web 1.37.x và Hasura cũ bỏ qua), một route mới của lõi cho app (`PUT /files/content`) mà bản cũ không có, và giao diện. Nếu bạn đã cài `shrimp-farm` 0.7.0, nó vẫn chạy trên 1.37.x (bảng của nó nằm yên, migration của app không tự đảo) nhưng tải tệp chứng nhận lên sẽ trả 404 cho tới khi web quay lại 1.38.0; `coop-finance` và `coop-ledger` trả 502 ở các trang đọc hộ gia đình khi Hasura quay về metadata cũ. Đặt `PREV=1.37.0` ở khối dưới. Từ 1.37.0 về 1.36.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): các bảng mới (`zalo_links`, `zalo_link_codes`, `zalo_inbound`, `zalo_conversations`, `zalo_cs_outbox`) và các cột mới (`zalo_credentials.app_id`, `webhook_secret_enc`, `assistant_requests.channel`, `zalo_user_id`) bị web 1.36.x bỏ qua; webhook `/api/public/zalo/webhook` trả 404 trên bản cũ nên Zalo tự bỏ sự kiện; relay `dxos-zalo` cũ chỉ gửi ZNS và không thuê hàng đợi trả lời. Chỉ một việc phải làm nếu bạn đã bật nhận tin từ Zalo: sau khi dừng web (`make web-stop`, hoặc `$COMPOSE stop web` ở loại C; khối bên dưới dừng nó ở dòng đầu, chạy việc này ngay sau dòng đó, khi postgres còn chạy) xoá các yêu cầu trợ lý của kênh Zalo còn tồn, bằng `docker exec -i opentea-postgres sh -c 'psql -U "$POSTGRES_USER" -d agrimarket -c "DELETE FROM platform.assistant_requests WHERE channel = '\''zalo'\''"'`, vì web 1.36.x không biết kênh này và sẽ lỗi khi hết hạn một yêu cầu không có `chat_id`. Chạy trước khi dừng web thì một yêu cầu tạo sau đó vẫn còn. Đặt `PREV=1.36.0` ở khối dưới. Từ 1.36.0 về 1.35.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): hai cột nullable mới của `platform.assistant_requests` (`message_id`, `photo_key`) và điều kiện `role` rộng hơn không làm web 1.35.x hỏng (nó không đọc chúng), và ảnh nằm yên dưới `intake/` trong `agrimarket-private`. Một việc phải làm trước khi lùi, vì `shrimp-farm` 0.3.0 cần người gửi: web 1.35.x không gửi bốn header `Requested-By-*`, nên một đề xuất `record_feeding` đang mở được duyệt trên bản cũ sẽ bị app từ chối (400 "Thiếu người ghi nhật ký.") và thành `failed`, không có dòng nhật ký nào không rõ người ghi. Để tránh đề xuất hỏng, trước khi lùi hãy quyết (duyệt hoặc từ chối) các đề xuất `record_feeding` đang mở rồi đưa `shrimp-farm` về 0.2.0 (chỉ làm được trên loại A và B, vì loại C không có `./dxos`): `git checkout v1.35.0`, chạy `./dxos upgrade miniapps/shrimp-farm` (web vẫn là 1.36.0 lúc này; 0.2.0 cần lõi từ 1.35.0 nên lệnh được chấp nhận), rồi chạy khối lùi bên dưới với `PREV=1.35.0` (khối A và B tự `git checkout v$PREV` lần nữa, không hại gì). Đặt `PREV=1.35.0` ở khối dưới. Từ 1.35.0 về 1.34.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): bảng `telemetry.alert_state` mới không ai đọc khi lùi (cứ để nguyên, `13-registered-assets.sql` của 1.34.0 không đụng tới nó), bộ nhận MQTT cũ không phát sự kiện ngưỡng nên `shrimp-farm` 0.2.0 (nếu đã nâng) vẫn chạy bằng lịch 30 phút như trước, và agent cũ gọi worker của nó theo lịch (worker vẫn khai `every_minutes`); đặt `PREV=1.34.0` ở khối dưới, và không đặt `DXOS_LABS` sau khi lùi. Từ 1.34.0 về 1.33.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): các cột mới của `platform.agent_proposals` đều nullable và web 1.33.x chỉ đọc, ghi các cột nó biết nên bỏ qua chúng; đặt `PREV=1.33.0` ở khối dưới, và không đặt `DXOS_LABS` sau khi lùi. Từ 1.33.0 về 1.32.0 không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy): 1.33.0 không thêm migration, chỉ đổi metadata Hasura, nên đặt `PREV=1.32.0` ở khối dưới (khối bỏ qua SQL lùi, khởi động bản cũ và khởi động lại Hasura để nạp metadata của nó). Từ 1.33.0 về 1.31.0 (hoặc từ 1.32.0) không cần script (gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài, từ bản clone đang chạy) (đặt `PREV=1.31.0`; khối gỡ `opentea-outbox` vì bản cũ không có nó): các bảng `core.outbox*` và ràng buộc `source` của `platform.system_alerts` mà 1.32.0 thêm không làm 1.31.x hỏng; chỉ cần dừng `opentea-outbox` (`docker rm -f opentea-outbox`) rồi khởi động bản cũ. Script lùi chỉ có ở hai bản (v1.31.0: `scripts/schema-move-rollback-tea.sql`; v1.30.0: `scripts/schema-move-rollback-core.sql`; cả hai có trong gói phát hành). Từ 1.31.0 về 1.30.x chạy script chè; về 1.29.x chạy script chè rồi script lõi (cả hai đều gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài; script lõi từ chối khi schema `app_tea` còn bảng; chỉ nó mới đặt lại `search_path`). Thứ tự luôn là: dừng những gì ghi vào cơ sở dữ liệu, chạy SQL lùi, rồi khởi động bản trước từ thư mục của chính nó và khởi động lại Hasura (Hasura đọc metadata từ thư mục nó được khởi động và chỉ lúc khởi động; metadata 1.31.0 ghi `schema: app_tea` và metadata 1.30.0 ghi `schema: core` sẽ không khớp với bảng đã về `public`). Mỗi khối dưới đây chạy các script đó qua `docker exec` vào container postgres, sau khi đã dừng web và n8n, nên không cần `psql` trên máy chủ. Chọn khối theo loại cài đặt (cách nhận biết ở mục trên).

Mỗi khối dưới đây đặt `PREV` ở dòng đầu rồi suy mọi lệnh sau từ nó, và chạy trong một subshell `( set -e; ... )`: lệnh nào lỗi thì các lệnh sau không chạy và terminal của bạn không bị đóng. `PREV` là 1.42.0 để lùi về 1.42.x (không script, đưa `tea-shop` về 0.4.1 trước nếu đã nâng lên 0.5.0), 1.41.0 để lùi về 1.41.x (không script, gỡ `rice-coop` trước nếu đã cài), 1.40.0 để lùi về 1.40.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.39.0 để lùi về 1.39.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.38.0 để lùi về 1.38.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.37.0 để lùi về 1.37.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.36.0 để lùi về 1.36.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.35.0 để lùi về 1.35.x (không script, gỡ `shrimp-farm` 0.3.0, `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.34.0 để lùi về 1.34.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.33.0 để lùi về 1.33.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.32.0 để lùi về 1.32.x (không script, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), 1.31.0 để lùi về 1.31.x (không script, gỡ `opentea-outbox`, `rice-coop` và `lychee-orchard`), 1.30.0 để lùi về 1.30.x (chỉ script chè, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài), hoặc một bản 1.29.x (script chè rồi script lõi, gỡ `rice-coop` và `lychee-orchard` trước nếu đã cài; khối tự quyết từ `PREV`).

**A. Bản clone mã nguồn, image dựng từ mã nguồn:**

```bash
# thư mục gốc của bản clone (bản 2.1.1)
PREV=1.30.0   # hoặc 1.42.0, 1.41.0, 1.40.0, 1.39.0, 1.38.0, 1.37.0, 1.36.0, 1.35.0, 1.34.0, 1.33.0, 1.32.0, 1.31.0, 1.29.0: bản muốn quay về (đúng số phiên bản, không phải mẫu 1.29.x)
(
set -e
git rev-parse -q --verify "refs/tags/v$PREV" >/dev/null || { echo "Không có tag v$PREV: đặt PREV đúng phiên bản, ví dụ 1.29.0" >&2; false; }
make web-stop
make stop-extras          # dừng cả n8n; web-stop chỉ dừng web
case "$PREV" in
  1.29.*|1.30.*) docker exec -i opentea-postgres sh -c 'psql -U "$POSTGRES_USER" -d agrimarket -v ON_ERROR_STOP=1' < scripts/schema-move-rollback-tea.sql ;;   # 1.42.x, 1.41.x, 1.40.x, 1.39.x, 1.38.x, 1.37.x, 1.36.x, 1.35.x, 1.34.x, 1.33.x, 1.32.x và 1.31.x giữ nguyên bố cục schema: không SQL
esac
case "$PREV" in
  1.29.*) docker exec -i opentea-postgres sh -c 'psql -U "$POSTGRES_USER" -d agrimarket -v ON_ERROR_STOP=1' < scripts/schema-move-rollback-core.sql ;;   # chỉ khi lùi về 1.29.x, và luôn sau script chè
esac
case "$PREV" in 1.29.*|1.30.*|1.31.*) docker rm -f opentea-outbox ;; esac   # bản cũ hơn 1.32.0 không có dxos-outbox, và `up -d` không gỡ container mồ côi
git checkout "v$PREV"
make platform-up
make web-up
)
# stop-extras cũng dừng piper, dxos-stt và mattermost; hai target trên không bật lại chúng: dùng make up-voice / make up-chat nếu bạn cần
```

**B. Bản clone mã nguồn, image dựng sẵn:**

```bash
# thư mục gốc của bản clone (bản 2.1.1)
PREV=1.30.0   # hoặc 1.42.0, 1.41.0, 1.40.0, 1.39.0, 1.38.0, 1.37.0, 1.36.0, 1.35.0, 1.34.0, 1.33.0, 1.32.0, 1.31.0, 1.29.0: bản muốn quay về (đúng số phiên bản, không phải mẫu 1.29.x)
(
set -e
git rev-parse -q --verify "refs/tags/v$PREV" >/dev/null || { echo "Không có tag v$PREV: đặt PREV đúng phiên bản, ví dụ 1.29.0" >&2; false; }
make web-stop
make stop-extras
case "$PREV" in
  1.29.*|1.30.*) docker exec -i opentea-postgres sh -c 'psql -U "$POSTGRES_USER" -d agrimarket -v ON_ERROR_STOP=1' < scripts/schema-move-rollback-tea.sql ;;   # 1.42.x, 1.41.x, 1.40.x, 1.39.x, 1.38.x, 1.37.x, 1.36.x, 1.35.x, 1.34.x, 1.33.x, 1.32.x và 1.31.x giữ nguyên bố cục schema: không SQL
esac
case "$PREV" in
  1.29.*) docker exec -i opentea-postgres sh -c 'psql -U "$POSTGRES_USER" -d agrimarket -v ON_ERROR_STOP=1' < scripts/schema-move-rollback-core.sql ;;   # chỉ khi lùi về 1.29.x, và luôn sau script chè
esac
case "$PREV" in 1.29.*|1.30.*|1.31.*) docker rm -f opentea-outbox ;; esac   # bản cũ hơn 1.32.0 không có dxos-outbox, và `up -d` không gỡ container mồ côi
git checkout "v$PREV"
make demo-up OPENTEA_VERSION="$PREV"   # không dùng make platform-up / make web-up ở đây: chúng tạo lại postgres và các dịch vụ từ tệp compose dev, không có tệp release và không có --env-file
docker restart opentea-hasura opentea-apisix   # demo-up của 1.29.0 không khởi động lại Hasura (container không bị tạo lại), nên nó còn giữ metadata mới với bảng ở schema khác; với 1.30.0 dòng này vô hại
)
```

**C. Gói phát hành:** gói của bản `PREV` phải đã được giải nén cạnh gói hiện tại (`../opentea-dx-os-$PREV`, giữ nguyên `docker/.env.local` của nó). Khối này viết cho gói của bản 1.46.0 trở xuống; từ 2.0.0 thư mục giải nén là `opencoop-dx-os-<số phiên bản>-deploy` (bên trong `opencoop-dx-os-<số phiên bản>-deploy.tar.gz`), nên một bản `PREV` từ 2.0.0 trở lên dùng `../opencoop-dx-os-$PREV-deploy` thay cho `../opentea-dx-os-$PREV` ở hai dòng của khối. Một cài đặt đi thẳng từ 1.29.x lên 1.43.0 không có thư mục của các bản giữa (1.30.0 đến 1.42.0), nên chỉ lùi được về 1.29.x (đặt `PREV` là bản 1.29.x đó); khối dừng ngay, trước khi dừng dịch vụ nào, nếu thiếu thư mục.

```bash
# thư mục của gói 2.1.1
PREV=1.30.0   # hoặc 1.42.0, 1.41.0, 1.40.0, 1.39.0, 1.38.0, 1.37.0, 1.36.0, 1.35.0, 1.34.0, 1.33.0, 1.32.0, 1.31.0, 1.29.0: bản muốn quay về (đúng số phiên bản, không phải mẫu 1.29.x)
(
set -e
[ -d "../opentea-dx-os-$PREV" ] || { echo "Không thấy ../opentea-dx-os-$PREV: giải nén gói $PREV cạnh gói này trước" >&2; false; }
export OPENTEA_VERSION=2.1.1          # tệp release bắt buộc biến này, kể cả khi chỉ dừng dịch vụ
COMPOSE="docker compose --env-file docker/.env.local -f docker/docker-compose.yml -f docker/docker-compose.release.yml"
$COMPOSE --profile workflow stop web n8n
case "$PREV" in
  1.29.*|1.30.*) docker exec -i opentea-postgres sh -c 'psql -U "$POSTGRES_USER" -d agrimarket -v ON_ERROR_STOP=1' < scripts/schema-move-rollback-tea.sql ;;   # 1.42.x, 1.41.x, 1.40.x, 1.39.x, 1.38.x, 1.37.x, 1.36.x, 1.35.x, 1.34.x, 1.33.x, 1.32.x và 1.31.x giữ nguyên bố cục schema: không SQL
esac
case "$PREV" in
  1.29.*) docker exec -i opentea-postgres sh -c 'psql -U "$POSTGRES_USER" -d agrimarket -v ON_ERROR_STOP=1' < scripts/schema-move-rollback-core.sql ;;   # chỉ khi lùi về 1.29.x, và luôn sau script chè
esac
case "$PREV" in 1.29.*|1.30.*|1.31.*) docker rm -f opentea-outbox ;; esac   # bản cũ hơn 1.32.0 không có dxos-outbox, và `up -d` không gỡ container mồ côi
cd "../opentea-dx-os-$PREV"
export OPENTEA_VERSION="$PREV"
COMPOSE="docker compose --env-file docker/.env.local -f docker/docker-compose.yml -f docker/docker-compose.release.yml"
$COMPOSE up -d --no-build              # cũng bật lại các dịch vụ tuỳ chọn, kể cả n8n: compose của bản cũ (1.46.0 trở xuống) không có profile `workflow`; dừng lại nếu bạn giữ chúng tắt (`$COMPOSE stop n8n`)
$COMPOSE restart hasura apisix         # nạp metadata của bản cũ
)
```

Lùi về 1.42.x, 1.41.x, 1.40.x, 1.39.x, 1.38.x, 1.37.x, 1.36.x, 1.35.x, 1.34.x, 1.33.x hoặc 1.32.x trên loại A hoặc B: `make stop-extras` đã bỏ đăng ký n8n (`n8n-notifications`) và `make platform-up` / `make demo-up` của 1.32.0 trở lên không đăng ký lại, nên Mattermost chỉ đẩy theo lịch 15 phút; chạy `make up-workflow` (sau khi nó kiểm n8n) để n8n nhận lại `core.notification.created`. Một lùi xuống dưới 1.32.0 (1.31.x, 1.30.x, 1.29.x) còn để n8n giữ bản `mattermost-push` của 1.32.0 (webhook và lịch 15 phút); muốn đẩy mỗi phút như cũ, nhập lại `workflows/mattermost-push.json` của bản cũ. Loại C (gói phát hành, không có `make`; có `./dxos` từ 2.0.2) chưa từng có đăng ký nào, và `make up-workflow` không có ở đó: sau khi đã nhập `mattermost-push` mới, bật nó bằng CLI của n8n và khởi động lại n8n, chạy từ thư mục gói (cùng tên, mẫu và đích với `make up-workflow`; `dxos-cli` không có image phát hành nên compose dựng nó từ `platform/cli` của gói):

```bash
# thư mục của gói đang chạy (ví dụ opencoop-dx-os-2.1.1-deploy)
export OPENTEA_VERSION=2.1.1          # số phiên bản của gói này; tệp release bắt buộc biến này
COMPOSE="docker compose --env-file docker/.env.local -f docker/docker-compose.yml -f docker/docker-compose.release.yml"
$COMPOSE --profile tools build --quiet dxos-cli && $COMPOSE --profile tools run --rm -T dxos-cli events subscribe n8n-notifications core.notification.created http://n8n:5678/webhook/outbox-notification
```

Điều cần xác nhận trước (đây là phép kiểm của `make up-workflow`): `docker exec opentea-n8n n8n list:workflow --active=true --onlyId` có `mattermost-push-wf` và `docker exec opentea-n8n n8n export:workflow --id=mattermost-push-wf` có chuỗi `outbox-notification`; chưa thì webhook trả 404 và sự kiện bị bỏ qua sau vài lần thử.

<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->
# ADR 0008: n8n là thành phần tuỳ chọn, Lõi khởi động không cần n8n

- **Trạng thái:** Đã chấp nhận
- **Ngày:** 2026-12-06
- **Task:** POF-50, làn C (Lõi chỉ gồm thành phần OSI và dựng từ mã nguồn)
- **Kế thừa:** [ADR 0001](./0001-n8n-workflow-engine.md) (n8n là engine workflow Tầng 1; ADR này thay phần "n8n chạy mặc định", giữ nguyên phần giấy phép và đường rút lui)

## Bối cảnh

n8n phát hành theo Sustainable Use License, không nằm trong danh sách OSI. Trước ADR này, dịch vụ `n8n` trong `docker/docker-compose.yml` không có profile và `make platform-up` nêu tên nó, nên người làm đúng phần Bắt đầu nhanh luôn tải và chạy một thành phần không phải OSI, dù Lõi không cần nó.

## Quyết định

1. Dịch vụ `n8n` thuộc profile compose `workflow`. Không lệnh mặc định nào (`make platform-up`, `make up-core`, `make up-headless`, `make up`, `docker compose up`) tải ảnh hay khởi động n8n. `make platform-up` không còn nêu tên `n8n`.
2. Cách duy nhất được tài liệu hoá để bật n8n là `make up-workflow` (nhóm `EXTRAS_WORKFLOW`); `make stop-extras` tắt nó và gỡ đăng ký sự kiện `n8n-notifications`. Mọi lệnh nêu tên `n8n` chạy với tệp compose của phiên bản này đều truyền `--profile workflow` (riêng `$COMPOSE stop n8n` ở bước lùi bản trong README chạy với tệp compose của bản cũ, không có profile, nên không cần cờ) (`ps`, `exec`, `restart`, `stop`, `down`, `run`). Tài liệu Docker chỉ nói profile tự bật cho `up` và `run`; với các lệnh khác chưa xác nhận, nên cờ được truyền rõ.
3. Khởi động lại sau migrate không đổi: n8n đang chạy thì được khởi động lại, n8n đang tắt thì không bao giờ bị bật.

## Cái gì cần n8n

- Các workflow trong `workflows/` (bản xuất n8n) và webhook của chúng qua gateway `/api/workflow/*` (route của gateway trỏ tới `n8n:5678`; hành vi khi n8n vắng mặt, ví dụ mã 502, chưa được kiểm).
- Workflow do mini-app mang theo: `tea-shop`, `hello-node` và app mẫu `platform/cli/tests/fixtures/workflow-app`. `./dxos install` nạp chúng vào n8n. Khi n8n đang tắt (hành vi `dxos` không đổi trong ADR này), nó chạy một container n8n tạm để nhập, nên **ảnh n8n được tải lúc cài**. Ngoài ra cài `tea-shop` luôn tạo ba đăng ký outbox tới `http://n8n:5678/webhook/app-tea-shop/<tên>` (`platform/cli/dxos_cli/commands.py`, `miniapps/tea-shop/app.yaml`). Không có container n8n thì tên `n8n` không phân giải được: lỗi tạm thời (`platform/outbox/classify.go`), thử lại 12 lần với khoảng chờ từ 5 giây đến tối đa 5 phút (khoảng 30 phút mỗi sự kiện, tuần tự theo từng đăng ký), rồi mỗi sự kiện để lại một dòng `core.outbox_failures` và một dòng `platform.system_alerts`. Kho ứng dụng có đưa `tea-shop` ra cho người quản trị, nên đây không chỉ là việc của người làm theo Bắt đầu nhanh. Có đổi hành vi này hay không (bỏ qua nhập và báo, hoặc không tạo đăng ký khi n8n tắt) là quyết định sản phẩm còn mở.
- Đẩy thông báo sang Mattermost qua webhook `outbox-notification` (đăng ký bởi `make up-workflow`).
- Kiểm thử khói `platform/tests/smoke-apps.sh` (mục `[n8n workflow]` và `hello-node acceptance`) và job CI `Mini-app Smoke`, `Browser Smoke (Store & Apps)`: các job này tự bật n8n bằng `make up-workflow`.

## Cái gì chạy khi không có n8n

Đăng nhập (Keycloak), bảng điều hành, Kho ứng dụng (trừ các app mang workflow nói trên), mini-app không có workflow, gateway, Hasura, dữ liệu mẫu, `dxos-outbox` (khi chưa cài app nào đăng ký tới n8n và chưa chạy `make up-workflow`, không có đăng ký nào tới n8n), agent với Ollama cục bộ, cảm biến, tài liệu. Không cần khoá API ngoài. CI chứng minh bằng bước "Core Without n8n" của job `Platform Smoke Test`: không có container n8n, không có ảnh n8n trên máy chạy, không đặt khoá API mô hình ngoài, Keycloak cấp token (password grant) cho một quản lý và trang bảng điều hành trả lời 200 với phiên dựng từ token đó. Luồng đăng nhập bằng biểu mẫu của web không được bước này thử; chưa chạy trên CI tại thời điểm viết ADR.

## Cách bật

```bash
make platform-up && make web-up   # Lõi
make up-workflow                  # thêm n8n (tải ảnh n8nio/n8n lần đầu)
```

## Hệ quả

- Người dùng Lõi không còn nhận thành phần không phải OSI mà không chọn.
- Khối A và B của phần nâng cấp trong README (dùng `make`): n8n đang chạy vẫn chạy và được khởi động lại sau migrate, n8n đang tắt để nguyên. Khối C (gói phát hành, không có Makefile): n8n bị dừng ở đầu khối và không được bật lại; chạy `$COMPOSE --profile workflow up -d n8n`. Lùi về bản cũ (1.46.0 trở xuống) trong khối C dùng compose của bản đó, không có profile, nên `up -d` bật lại n8n.
- Cài `tea-shop` hoặc `hello-node` khi n8n tắt đều tải ảnh n8n để nhập tạm. Cảnh báo outbox chỉ áp dụng cho `tea-shop`: workflow `ping` của `hello-node` (`miniapps/hello-node/app.yaml`) không có `on:` nên không tạo đăng ký outbox nào. Muốn tránh: bật n8n trước (`make up-workflow`) hoặc không cài các app đó. Đây là giới hạn đã biết, chưa đổi trong ADR này.

## Đường rút lui

Giữ nguyên ADR 0001: thay n8n bằng Kestra (Apache-2.0) theo bốn bước ở đó, rồi bỏ dịch vụ `n8n`, schema `n8n` và dòng n8n trong danh sách phần mềm bên thứ ba.

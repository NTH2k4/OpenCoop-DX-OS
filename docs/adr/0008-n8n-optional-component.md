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
2. Cách duy nhất được tài liệu hoá để bật n8n là `make up-workflow` (nhóm `EXTRAS_WORKFLOW`); `make stop-extras` tắt nó và gỡ đăng ký sự kiện `n8n-notifications`. Lệnh có tên dịch vụ rõ ràng (`docker compose run n8n`, `restart n8n`, `exec n8n`) tự bật profile.
3. Khởi động lại sau migrate không đổi: n8n đang chạy thì được khởi động lại, n8n đang tắt thì không bao giờ bị bật.

## Cái gì cần n8n

- Các workflow trong `workflows/` (bản xuất n8n) và webhook của chúng qua gateway `/api/workflow/*` (không có n8n thì gateway trả 502 sau bước xác thực JWT).
- Workflow do mini-app mang theo: `tea-shop`, `hello-node` và app mẫu `platform/cli/tests/fixtures/workflow-app`. `./dxos install` nạp chúng vào n8n; khi n8n đang tắt, nó chạy một container n8n tạm để nhập (nên ảnh n8n được tải lúc đó) và workflow chỉ có hiệu lực sau `make up-workflow`. Cài các app này là việc làm chủ động của người quản trị, không nằm trong Bắt đầu nhanh.
- Đẩy thông báo sang Mattermost qua webhook `outbox-notification` (đăng ký bởi `make up-workflow`).
- Kiểm thử khói `platform/tests/smoke-apps.sh` (mục `[n8n workflow]` và `hello-node acceptance`) và job CI `Mini-app Smoke`, `Browser Smoke (Store & Apps)`: các job này tự bật n8n bằng `make up-workflow`.

## Cái gì chạy khi không có n8n

Đăng nhập (Keycloak), bảng điều hành, Kho ứng dụng, mini-app không có workflow, gateway, Hasura, dữ liệu mẫu, `dxos-outbox` (không có đăng ký n8n thì không gửi gì tới đó), agent với Ollama cục bộ, cảm biến, tài liệu. Không cần khoá API ngoài. CI chứng minh bằng bước "Core Without n8n" của job `Platform Smoke Test`: không có container n8n, không có ảnh n8n trên máy chạy, không đặt khoá API mô hình ngoài, đăng nhập được và trang bảng điều hành trả lời.

## Cách bật

```bash
make platform-up && make web-up   # Lõi
make up-workflow                  # thêm n8n (tải ảnh n8nio/n8n lần đầu)
```

## Hệ quả

- Người dùng Lõi không còn nhận thành phần không phải OSI mà không chọn.
- Ai đang chạy n8n sẵn không phải làm gì: lệnh `make platform-up` không tắt nó, và cái đang chạy vẫn được khởi động lại sau migrate.
- Cài một mini-app có workflow khi n8n tắt vẫn tải ảnh n8n để nhập tạm; muốn tránh, không cài các app đó hoặc bật n8n có chủ đích. Đây là giới hạn đã biết, chưa đổi trong ADR này.

## Đường rút lui

Giữ nguyên ADR 0001: thay n8n bằng Kestra (Apache-2.0) theo bốn bước ở đó, rồi bỏ dịch vụ `n8n`, schema `n8n` và dòng n8n trong danh sách phần mềm bên thứ ba.

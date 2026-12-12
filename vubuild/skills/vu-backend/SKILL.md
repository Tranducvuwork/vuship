---
name: vu-backend
description: Xây backend, cơ sở dữ liệu, xác thực và thanh toán an toàn (api: endpoint/service; db: schema, migration, index, query; framework: Next.js/Turborepo/monorepo; auth: đăng nhập, phiên, phân quyền; payment: tích hợp cổng thanh toán, webhook, idempotency; shopify: app/theme; agentize: bọc code có sẵn thành CLI/API/MCP cho agent dùng). Thay đổi auth, payment, migration luôn đi kèm test phân quyền và kế hoạch rollback.
---

# Vubuild Backend — API, Database, Auth, Payment

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Đọc ngữ cảnh]          -> Framework, ORM, cấu trúc service, convention lỗi/log, test hiện có
            │
            ▼
[2. Thiết kế contract]     -> Endpoint/schema/sự kiện: input, output, lỗi, quyền truy cập
            │                  🛑 DỪNG CHỜ NGƯỜI DUYỆT nếu đổi API công khai, schema DB, auth hoặc payment
            ▼
[3. Test trước (AI)]       -> Test cho đường thành công + lỗi + phân quyền (ai KHÔNG được làm gì)
            │
            ▼
[4. Triển khai (AI)]       -> Validate input ở biên; transaction khi ghi nhiều bảng; không log secrets
            │
            ▼
[5. Migration & Rollback]  -> Migration tách bước, chạy được lại, có đường lùi; thử trên DB local/test
            │
            ▼
[6. Kiểm chứng]            -> Toàn bộ test pass; gọi thử endpoint; handoff → /vu-review --security
```

## Các chế độ

| Chế độ | Trọng tâm |
|---|---|
| `api` (mặc định) | REST/GraphQL/RPC, service, job nền, queue |
| `db` | Schema, migration, index, tối ưu query (đo EXPLAIN trước/sau) |
| `framework` | Next.js (App Router, server actions), Turborepo, cấu trúc monorepo |
| `auth` | Đăng nhập, session/JWT, OAuth, RBAC; giữ phiên cũ khi nâng cấp |
| `payment` | Checkout, webhook có xác minh chữ ký, idempotency key, đối soát; chỉ dùng chế độ test |
| `shopify` | Shopify app (Admin API, webhook) và theme (Liquid) |
| `agentize` | Bọc logic có sẵn thành CLI / HTTP API / MCP server có schema rõ ràng |

## Quy tắc vận hành bắt buộc

1. **Không bao giờ hard-code secrets.** Đọc từ biến môi trường; thêm tên biến vào `.env.example`.
2. **Migration phá dữ liệu** (xoá cột/bảng, đổi kiểu) → bắt buộc hỏi người dùng và có bản sao lưu/đường lùi.
3. **`payment`: chỉ dùng khoá test và thẻ test của nhà cung cấp.** Không chạy giao dịch thật.
4. **`auth`: phải có test âm** — người dùng A không đọc/sửa được dữ liệu của B; token hết hạn bị từ chối.
5. Kết thúc bằng handoff: contract, migration, test đã chạy, rủi ro → `/vu-review --security`.

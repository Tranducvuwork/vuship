---
name: vu-ship
description: Giao hàng an toàn (Kiểm tra review đã SẴN SÀNG -> Tạo nhánh nếu đang ở main -> Commit theo chuẩn -> Người duyệt trước khi push -> Push & mở PR -> Deploy chỉ khi được cho phép -> Báo link PR/deploy). Dùng khi công việc đã qua vu-review và người dùng muốn commit, push, mở PR hoặc deploy.
---

# Vubuild Ship — Commit, PR, Deploy

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Kiểm tra sẵn sàng]      -> Có kết luận SẴN SÀNG từ /vu-review? Test đang pass? Không có secrets trong diff?
            │
            ▼
[2. Nhánh]                  -> Đang ở main/master → tạo nhánh mới (feat/…, fix/…)
            │
            ▼
[3. Commit]                 -> Message rõ ràng: <type>: <tóm tắt> + thân giải thích "vì sao"
            │
            ▼
[4. Người duyệt push]       -> DỪNG CHỜ NGƯỜI DUYỆT: hiện tên nhánh, danh sách commit, file sẽ push
            │
            ▼
[5. Push & PR]              -> git push -u; gh pr create với mô tả: thay đổi, cách test, rủi ro, rollback
            │
            ▼
[6. Deploy (tuỳ chọn)]      -> CHỈ khi người dùng yêu cầu rõ; dùng lệnh deploy có sẵn của dự án → báo URL
```

## Quy tắc vận hành bắt buộc

1. **Chưa qua `/vu-review` hoặc test đang fail → không ship.** Báo người dùng và đề xuất chạy `/vu-review` trước.
2. **Không bao giờ commit file bí mật** (`.env`, khoá API, credentials). Nếu thấy trong diff → dừng và cảnh báo.
3. **Không force-push, không merge PR, không push thẳng lên main** trừ khi người dùng yêu cầu rõ ràng cho đúng lần đó.
4. **Deploy là hành động ra bên ngoài** — luôn hỏi lại trước khi chạy, kể cả khi đã được duyệt push.
5. **Báo cáo cuối:** tên nhánh, mã commit, link PR, link deploy (nếu có), và việc còn lại.

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `cm` | Chỉ commit (bước 1–3) |
| `push` | Commit + push, không mở PR |
| `pr` | Commit + push + mở PR (mặc định) |
| `deploy` | Thêm Bước 6 sau khi PR đã mở |

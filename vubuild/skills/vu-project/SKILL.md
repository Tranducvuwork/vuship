---
name: vu-project
description: Khởi tạo và quản lý dự án (bootstrap: dựng dự án mới; organize: sắp xếp lại file an toàn; issue: biến GitHub issue thành plan; kanban: xem tiến độ các plan; progress: đối soát tiến độ giao hàng; handoff: lưu ngữ cảnh để chuyển phiên/người; port: phân tích và lên kế hoạch chuyển một tính năng từ dự án/ngôn ngữ khác sang).
---

# Vubuild Project — Khởi tạo & Quản lý dự án

## Sơ đồ luồng 4 bước bắt buộc

```
[1. Xác định chế độ]       -> bootstrap | organize | issue | kanban | progress | handoff | port
            │
            ▼
[2. Khảo sát]              -> Cấu trúc repo, plans/, issue, git log, công cụ đang dùng
            │
            ▼
[3. Đề xuất]               -> Cấu trúc / danh sách di chuyển / plan / báo cáo
            │                  🛑 DỪNG CHỜ NGƯỜI DUYỆT trước khi tạo dự án, di chuyển hay xoá file
            ▼
[4. Thực hiện & Xác minh]  -> Build/test vẫn chạy sau thay đổi; báo cáo kết quả
```

## Các chế độ

| Chế độ | Việc làm |
|---|---|
| `bootstrap "<ý tưởng>"` | Hỏi stack (gợi ý mặc định) → dựng khung tối thiểu chạy được: README, CLAUDE.md, lint, test mẫu, `.gitignore`, `.env.example` |
| `organize` | Đề xuất cấu trúc thư mục mới; di chuyển bằng `git mv`; cập nhật import; build/test lại |
| `issue <số/url>` | Đọc issue + code liên quan → `plans/.../plan.md` (không code) |
| `kanban` | Bảng các plan trong `plans/`: Draft / Approved / Đang làm / Xong, phase còn lại |
| `progress` | So plan với commit thực tế: phase nào xong có bằng chứng, phase nào trễ, rủi ro |
| `handoff` | Ghi `HANDOFF.md`: mục tiêu, đã làm, đang dở, quyết định, lệnh để tiếp tục, câu hỏi mở |
| `port "<nguồn → đích>"` | Phân tích tính năng ở nguồn → bản đồ tương ứng ở đích → plan chuyển đổi + rủi ro |

## Quy tắc vận hành bắt buộc

1. **Không xoá file** khi sắp xếp; chỉ di chuyển. File nghi là rác → liệt kê để người dùng quyết.
2. **`organize` phải giữ build/test xanh**; vỡ thì hoàn tác bước đó.
3. **`handoff` phải đủ để người khác tiếp tục mà không cần hỏi lại.**
4. **`port`: tôn trọng giấy phép** của mã nguồn gốc; ghi rõ giấy phép trong plan.

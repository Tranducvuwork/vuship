---
name: vu-diagram
description: Vẽ sơ đồ và trình bày trực quan dựa trên bằng chứng từ code (mermaid: sơ đồ Mermaid v11 nhúng Markdown; excalidraw: sơ đồ phong cách vẽ tay; map: bản đồ hệ thống tương tác HTML; graph: sơ đồ kỹ thuật chất lượng xuất bản SVG; preview: giải thích dự án bằng hình; showcase: trang trưng bày tính năng/kết quả). Mọi khối trên sơ đồ phải truy ngược được về file hoặc tài liệu thật.
---

# Vubuild Diagram — Sơ đồ & Trình bày trực quan

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Câu hỏi sơ đồ]         -> Người xem cần hiểu điều gì? (luồng dữ liệu, kiến trúc, trạng thái, tuần tự)
            │
            ▼
[2. Thu bằng chứng]        -> Đọc code: module, gọi hàm, bảng DB, sự kiện, dịch vụ ngoài
            │
            ▼
[3. Chọn loại sơ đồ]       -> flowchart | sequence | state | ER | C4/kiến trúc | timeline
            │
            ▼
[4. Vẽ (AI)]               -> Tối đa ~15 khối/sơ đồ; tách nhiều sơ đồ nếu phức tạp; chú thích nguồn
            │
            ▼
[5. Kiểm tra hiển thị]     -> Render thử (mermaid-cli / trình duyệt), sáng + tối; sửa chữ đè, mũi tên chéo
```

## Các chế độ

| Chế độ | Đầu ra |
|---|---|
| `mermaid` (mặc định) | Khối ```mermaid trong Markdown, cú pháp v11, đã render thử |
| `excalidraw` | File `.excalidraw` (JSON) phong cách vẽ tay |
| `map` | Trang HTML tương tác: click khối để xem file/mô tả |
| `graph` | SVG sạch cho tài liệu/slide, dùng màu theo theme |
| `preview` | Giải thích dự án bằng 3–5 hình: tổng quan → luồng chính → dữ liệu |
| `showcase` | Trang HTML trưng bày tính năng/kết quả (ảnh chụp, số liệu, demo) |

## Quy tắc vận hành bắt buộc

1. **Không vẽ thứ không có trong code.** Thành phần dự kiến/chưa làm phải đánh dấu nét đứt và ghi "dự kiến".
2. **Mỗi sơ đồ một ý.** Không nhồi toàn bộ hệ thống vào một hình.
3. **Phải render thử** trước khi báo xong; lỗi cú pháp Mermaid là lỗi.
4. Lưu sơ đồ cạnh tài liệu liên quan (`docs/diagrams/`), ghi danh sách file nguồn bên dưới.

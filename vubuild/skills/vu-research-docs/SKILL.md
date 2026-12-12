---
name: vu-research-docs
description: Nghiên cứu kỹ thuật có trích dẫn và quản lý tri thức dự án (research: nghiên cứu có nguồn; brief: viết research brief sẵn sàng ra quyết định; seek: tìm tài liệu chính thức mới nhất của thư viện/API; docs: cập nhật README/docs; interview: phỏng vấn rồi biến quyết định thành tài liệu/ADR; journal: nhật ký kỹ thuật; retro: retrospective dựa trên bằng chứng; llms: tạo llms.txt; mintlify: site docs Mintlify; bundle: đóng gói codebase để review; graph: bản đồ tri thức/ngữ nghĩa code).
---

# Vubuild Research & Docs — Nghiên cứu và Tri thức dự án

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Câu hỏi / mục tiêu]    -> Cần quyết định gì? Đọc cho ai? Phạm vi & thời hạn thông tin
            │
            ▼
[2. Thu thập nguồn]        -> Ưu tiên: docs chính thức > mã nguồn > changelog/issue > blog. Ghi ngày truy cập
            │
            ▼
[3. Tổng hợp (AI)]         -> Tách: CÓ NGUỒN / SUY LUẬN / CHƯA RÕ; mâu thuẫn giữa các nguồn ghi rõ
            │
            ▼
[4. Ghi tài liệu]          -> Lưu đúng chỗ: docs/, research/, docs/adr/, JOURNAL.md, llms.txt…
            │                  🛑 DỪNG CHỜ NGƯỜI DUYỆT nếu ghi đè tài liệu có sẵn hoặc publish site docs
            ▼
[5. Handoff]               -> Kết luận ngắn + link tài liệu + bước tiếp theo
```

## Các chế độ

| Chế độ | Đầu ra |
|---|---|
| `research "<câu hỏi>"` (mặc định) | `research/<ngày>-<slug>.md`: kết luận, so sánh, nguồn có link + ngày |
| `brief "<quyết định>"` | 1 trang: bối cảnh, phương án, tiêu chí, khuyến nghị, câu hỏi mở |
| `seek "<thư viện/API>"` | Cách dùng đúng theo phiên bản đang cài trong repo, link docs chính thức |
| `docs` | Cập nhật README/docs khớp với code hiện tại; xoá hướng dẫn lỗi thời |
| `interview "<chủ đề>"` | Hỏi người dùng từng câu → ADR / spec / quy trình |
| `journal` | Thêm mục nhật ký: ngày, đã làm, quyết định, vì sao, bài học |
| `retro "<giai đoạn>"` | Từ git log, PR, issue: điều tốt, điều chưa tốt, hành động cụ thể |
| `llms` | Tạo/cập nhật `llms.txt` (chỉ mục tài liệu thân thiện với LLM) |
| `mintlify` | Dựng/kiểm tra site docs Mintlify (`mint.json`/`docs.json`, link gãy) |
| `bundle` | Đóng gói codebase thành 1 file để review/hỏi AI (loại bỏ secrets, file build) |
| `graph` | Bản đồ module, phụ thuộc, khái niệm chính → Markdown/Mermaid |

## Quy tắc vận hành bắt buộc

1. **Mọi khẳng định quan trọng phải có nguồn và ngày.** Không có nguồn → ghi "suy luận" hoặc "chưa rõ".
2. **Không sao chép nguyên văn dài** từ nguồn có bản quyền; tóm tắt bằng lời của mình.
3. **`bundle`: luôn loại `.env`, khoá, dữ liệu cá nhân** trước khi đóng gói.
4. **Retro và journal chỉ dựa trên bằng chứng** (commit, PR, log), không đổ lỗi cá nhân.

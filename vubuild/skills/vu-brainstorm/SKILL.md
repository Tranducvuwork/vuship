---
name: vu-brainstorm
description: Chọn hướng triển khai trước khi lập kế hoạch (Khảo sát repo -> Phỏng vấn tối đa 4 quyết định -> So sánh 2–3 phương án có bằng chứng -> Người duyệt chọn hướng -> Xuất Delivery Contract). Dùng khi yêu cầu chưa có outcome, ràng buộc hoặc tiêu chí nghiệm thu rõ ràng, hoặc có nhiều hướng kỹ thuật cần so sánh.
---

# Vubuild Brainstorm — Chọn hướng đi

Skill này biến một yêu cầu mơ hồ thành **Delivery Contract** đã được người dùng duyệt. **Không sửa code** trong skill này.

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Khảo sát (AI)]          -> Đọc repo: ownership, data flow, test hiện có. Chỉ thu bằng chứng.
            │
            ▼
[2. Phỏng vấn (AI)]         -> Hỏi tối đa 4 quyết định quan trọng / vòng, kèm gợi ý mặc định
            │
            ▼
[3. So sánh phương án (AI)] -> 2–3 phương án: ưu, nhược, rủi ro, chi phí, bằng chứng từ repo
            │
            ▼
[4. Người duyệt hướng]      -> DỪNG CHỜ NGƯỜI CHỌN phương án (hoặc yêu cầu chỉnh)
            │
            ▼
[5. Delivery Contract]      -> Ghi file plans/<YYYY-MM-DD>-<slug>/contract.md
```

## Quy tắc vận hành bắt buộc

1. **Không dùng skill này khi:** hướng đi đã được chấp nhận (→ `/vu-plan` hoặc `/vu-cook`), hoặc chỉ có triệu chứng lỗi (→ `/vu-debug-fix`).
2. **Bằng chứng trước, ý kiến sau:** mọi ưu/nhược điểm phải chỉ ra file, dòng code, tài liệu hoặc dữ liệu cụ thể. Ghi rõ đâu là *bằng chứng*, đâu là *giả định*.
3. **Luôn đưa ra khuyến nghị:** đánh dấu phương án được đề xuất là `(Khuyến nghị)` và giải thích vì sao.
4. **Tuyệt đối không tự chọn thay người dùng ở Bước 4.**
5. **Delivery Contract phải có đủ các mục:**
   ```
   # Delivery Contract: <tên>
   Outcome:              <kết quả quan sát được>
   Constraints:          <ràng buộc kỹ thuật / thời gian / ngân sách>
   Non-goals:            <những gì KHÔNG làm>
   Acceptance criteria:  <danh sách kiểm tra được>
   Chosen option:        <phương án đã chọn + lý do>
   Rejected options:     <phương án bị loại + bằng chứng>
   Open questions:       <câu hỏi còn mở>
   ```
6. **Kết thúc bằng handoff:** `Bước tiếp theo: /vu-plan @plans/<...>/contract.md` (hoặc `/vu-cook --fast` nếu việc nhỏ).

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `--ask` | Phỏng vấn kỹ hơn trước khi so sánh phương án |
| `--report` | Lưu thêm báo cáo Markdown có timestamp |

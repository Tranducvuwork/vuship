---
name: vu-mkt-strategy
description: Nghiên cứu và chiến lược marketing dựa trên bằng chứng (init: thiết lập ngữ cảnh marketing của dự án; research: nghiên cứu thị trường/audience có nguồn; competitor: phân tích đối thủ công bằng; pricing: phương án giá & gói; brand: hệ thống thương hiệu, giọng văn, messaging; ideas: ý tưởng marketing có thể thử nghiệm; psychology: thuyết phục có đạo đức; free-tool: đánh giá làm công cụ miễn phí để kéo khách; creative: creative direction brief; plan: biến bằng chứng thành marketing plan).
---

# Vubuild Marketing Strategy — Nghiên cứu & Chiến lược

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Ngữ cảnh]              -> Đọc marketing/CONTEXT.md (tạo bằng `init` nếu chưa có): sản phẩm, audience, mục tiêu, ngân sách, kênh
            │
            ▼
[2. Thu bằng chứng (AI)]   -> Nguồn công khai có link + NGÀY; dữ liệu người dùng cung cấp
            │
            ▼
[3. Phân tích (AI)]        -> Theo chế độ; tách CÓ NGUỒN / NGƯỜI DÙNG CUNG CẤP / SUY LUẬN / CHƯA RÕ
            │
            ▼
[4. Người duyệt]           -> 🛑 DỪNG CHỜ NGƯỜI CHẤP NHẬN kết luận/claim trước khi dùng cho kế hoạch & nội dung
            │
            ▼
[5. Lưu & Handoff]         -> marketing/<YYYY-MM-DD>-<slug>/<chế độ>.md → đề xuất /vu-campaign hoặc /vu-content
```

## Các chế độ

| Chế độ | Đầu ra |
|---|---|
| `init` | `marketing/CONTEXT.md`: sản phẩm, giá, audience, đối thủ đã biết, kênh, KPI, giọng văn, từ cấm |
| `research "<câu hỏi>"` | Quy mô/xu hướng, nỗi đau audience, giải pháp thay thế, khoảng trống — có nguồn |
| `competitor "<đối thủ>"` | Bảng so sánh định vị, giá, kênh, thông điệp, điểm mạnh/yếu — công bằng, có nguồn |
| `pricing` | 2–3 phương án giá/gói, giả định, rủi ro, cách thử nghiệm |
| `brand` | Định vị, giá trị, giọng văn (nên/không nên), thông điệp theo phân khúc |
| `ideas "<mục tiêu>"` | 10+ ý tưởng, mỗi ý: giả thuyết, chi phí, cách đo, thời gian |
| `psychology "<tài sản>"` | Áp dụng nguyên tắc thuyết phục (bằng chứng xã hội, khan hiếm thật…) — không thao túng |
| `free-tool "<ý tưởng>"` | Đánh giá công cụ miễn phí: nhu cầu tìm kiếm, công sức, khả năng chuyển đổi |
| `creative "<chiến dịch>"` | Creative brief: insight, ý tưởng lớn, tone, tham chiếu hình ảnh, điều bắt buộc/cấm |
| `plan` | Marketing plan: mục tiêu, audience, kênh, owner, mốc, ngân sách, KPI, rủi ro |

## Quy tắc vận hành bắt buộc

1. **Không bịa số liệu** (thị phần, conversion, giá đối thủ). Thiếu → "CHƯA RÕ" + cách lấy.
2. **So sánh đối thủ phải công bằng và kiểm chứng được;** không nói xấu, không claim không có nguồn.
3. **Thuyết phục có đạo đức:** không khan hiếm giả, đếm ngược giả, đánh giá giả, dark pattern.
4. `plan` chỉ dùng bằng chứng đã được duyệt ở Bước 4.

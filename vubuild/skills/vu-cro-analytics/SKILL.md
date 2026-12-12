---
name: vu-cro-analytics
description: Đo lường và tối ưu chuyển đổi (analytics: baseline & đo hiệu quả marketing; dashboard: bảng số liệu/tài sản marketing local; ab-test: thiết kế thí nghiệm đo được; form-cro: audit form không phải đăng ký — checkout, liên hệ, báo giá; onboarding-cro: cải thiện kích hoạt sau đăng ký; gamification: thiết kế yếu tố game có đạo đức). Không bao giờ thay dữ liệu thiếu bằng số ước đoán.
---

# Vubuild CRO & Analytics — Đo lường & Tối ưu chuyển đổi

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Câu hỏi đo lường]      -> Funnel nào, bước nào, phân khúc nào, khoảng thời gian nào
            │
            ▼
[2. Baseline]              -> Lấy số liệu thật (file export, analytics, DB). Không có → DỪNG và hướng dẫn cách lấy
            │
            ▼
[3. Chẩn đoán (AI)]        -> Điểm rơi rớt, ma sát (form, tốc độ, thông điệp, lỗi), giả thuyết xếp theo tác động
            │
            ▼
[4. Đề xuất thí nghiệm]    -> Giả thuyết, biến thể, chỉ số chính, guardrail, cỡ mẫu, thời gian
            │                  🛑 DỪNG CHỜ NGƯỜI DUYỆT trước khi đổi trang thật hoặc bật thí nghiệm
            ▼
[5. Triển khai]            -> Thay đổi code/nội dung qua /vu-frontend hoặc /vu-content; gắn tracking
            │
            ▼
[6. Đọc kết quả]           -> So với baseline; có ý nghĩa thống kê không; quyết định giữ / bỏ / thử tiếp
```

## Các chế độ

| Chế độ | Đầu ra |
|---|---|
| `analytics` (mặc định) | Baseline, KPI theo kênh/phân khúc, so sánh trước–sau, kế hoạch tracking (sự kiện, UTM) |
| `dashboard` | Bảng số liệu/tài sản marketing local (HTML/Markdown) từ file người dùng cung cấp |
| `ab-test "<giả thuyết>"` | Thiết kế A/B: chỉ số chính + guardrail, cỡ mẫu, thời gian, tiêu chí dừng |
| `form-cro "<form>"` | Audit form: số trường, nhãn, lỗi, mobile, tin cậy → danh sách sửa xếp theo tác động |
| `onboarding-cro` | Luồng ngày 1–7: khoảnh khắc "aha", điểm bỏ cuộc, email/thông báo hỗ trợ |
| `gamification "<mục tiêu>"` | Tiến độ, huy hiệu, streak… có đạo đức: không gây nghiện, không ép buộc |

## Quy tắc vận hành bắt buộc

1. **Không bịa tỉ lệ chuyển đổi, uplift hay doanh thu dự kiến.** Không có dữ liệu → nói rõ.
2. **Không kết luận thí nghiệm sớm** khi chưa đủ cỡ mẫu/thời gian đã định.
3. **Tracking tôn trọng quyền riêng tư:** không gửi dữ liệu cá nhân lên URL, tuân thủ đồng ý cookie.
4. Gamification và CRO **không dùng dark pattern** (ẩn nút huỷ, ép đăng ký, giả khan hiếm).

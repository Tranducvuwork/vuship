---
name: vu-marketing
description: Quy trình Marketing Growth 4 phase chuẩn Human-in-the-Loop (Nghiên cứu có nguồn & ngày -> Người duyệt bằng chứng -> Kế hoạch / launch / campaign -> Người duyệt kế hoạch trước khi tốn tiền -> Viết copy, SEO, email, social dạng nháp -> Người duyệt cuối trước khi đăng/chi tiền/liên hệ khách -> Đo lường so với baseline & đề xuất A/B test). Dùng cho nghiên cứu thị trường, đối thủ, giá, kế hoạch marketing, nội dung và tối ưu chuyển đổi.
---

# Vubuild Marketing — Từ bằng chứng đến tăng trưởng

## Sơ đồ luồng 4 phase bắt buộc

```
[0. Khung đầu vào]            -> Outcome kinh doanh, audience, thị trường, thời gian, ngân sách, baseline đo lường
            │
            ▼
[1. Nghiên cứu (AI)]          -> Thị trường → (đối thủ) → (giá). Mọi claim có NGUỒN + NGÀY
            │
            ▼
[1b. Người duyệt bằng chứng]  -> DỪNG CHỜ NGƯỜI CHẤP NHẬN các claim sẽ dùng
            │
            ▼
[2. Chiến lược (AI)]          -> Brand/messaging → Marketing plan → Launch phases → Campaign plan
            │
            ▼
[2b. Người duyệt kế hoạch]    -> DỪNG CHỜ NGƯỜI DUYỆT trước khi sản xuất nội dung (chọn trước khi tốn tiền!)
            │
            ▼
[3. Sản xuất nội dung (AI)]   -> Copy → SEO article → Email sequence → Social posts → brief ảnh/video
            │                    (TẤT CẢ ở dạng NHÁP, lưu trong marketing/<YYYY-MM-DD>-<slug>/)
            ▼
[3b. Người duyệt cuối]        -> DỪNG CHỜ NGƯỜI QUYẾT: Duyệt / Sửa / Trả lại  — trước khi đăng, chi tiền, gửi email
            │
            ▼
[4. Đo lường & Tối ưu (AI)]   -> So sánh với baseline → đề xuất A/B test → tối ưu form / onboarding
```

## Skill con theo phase

Khi tới mỗi phase, đọc và làm theo `SKILL.md` của skill con tương ứng:

| Phase | Skill con | Chế độ thường dùng |
|---|---|---|
| 0–1 Nghiên cứu | `/vu-mkt-strategy` | `init`, `research`, `competitor`, `pricing` |
| 2 Chiến lược | `/vu-mkt-strategy` → `/vu-campaign` | `brand`, `creative`, `plan` → `campaign`, `launch`, `ads`, `affiliate`, `referral` |
| 3 Nội dung | `/vu-content` + `/vu-media` | `program`, `copy`, `seo`, `email`, `social`, `slides` + `image`, `video`, `thumbnail` |
| 4 Đo lường | `/vu-cro-analytics` | `analytics`, `ab-test`, `form-cro`, `onboarding-cro` |

## Quy tắc vận hành bắt buộc

1. **Phân loại mọi thông tin thành 4 nhóm:** *Có nguồn* (link + ngày) / *Người dùng cung cấp* / *Suy luận* / *Chưa rõ*. Không trộn lẫn.
2. **Không bịa số liệu.** Không tự đặt tỉ lệ chuyển đổi, dung lượng thị trường, giá đối thủ. Thiếu dữ liệu → ghi "Chưa rõ" và đề xuất cách lấy.
3. **Không tự đăng, không tự gửi, không tự chi tiền.** Skill chỉ tạo bản nháp; đăng bài, gửi email, chạy quảng cáo luôn chờ Bước 3b và do người dùng quyết.
4. **Claim nội dung phải khớp bằng chứng đã duyệt ở 1b.** Không dùng từ ngữ cam kết tuyệt đối (100%, dứt điểm, số 1…) nếu không có nguồn.
5. **Đầu ra mỗi phase lưu file:**
   ```
   marketing/<YYYY-MM-DD>-<slug>/
     01-research.md       # claims + nguồn + ngày + phân loại
     02-plan.md           # mục tiêu, kênh, owner, mốc, KPI, rủi ro
     03-drafts/           # copy, seo, email, social, brief media
     04-measurement.md    # baseline, kết quả, đề xuất thử nghiệm
   ```
6. **Có thể chỉ chạy một phần** khi người dùng chỉ cần một việc (ví dụ chỉ viết email) — nhưng vẫn giữ các điểm dừng duyệt liên quan.

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `research` | Chỉ Phase 1 |
| `plan` | Phase 2 từ research đã duyệt |
| `content <kênh>` | Phase 3 cho một kênh: `copy`, `seo`, `email`, `social` |
| `measure` | Phase 4: baseline, A/B test, CRO |

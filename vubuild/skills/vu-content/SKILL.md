---
name: vu-content
description: Sản xuất nội dung marketing dạng nháp (program: kế hoạch nội dung & lịch; copy: copy chuyển đổi cho landing/ads/sản phẩm; seo: nghiên cứu từ khoá, bài viết chuẩn SEO, audit SEO; email: email & chuỗi email; social: bài mạng xã hội & lịch đăng; youtube: chuyển thể nội dung YouTube thành bài viết/social; slides: deck HTML chiến lược; hub: duyệt/sắp xếp kho tài sản marketing local). Tất cả chỉ là bản nháp — không tự đăng, không tự gửi.
---

# Vubuild Content — Copy, SEO, Email, Social

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Đầu vào]               -> marketing/CONTEXT.md + brand voice + claim đã duyệt + brief từ /vu-campaign
            │
            ▼
[2. Dàn ý / Góc tiếp cận]  -> 3–5 góc (hoặc tiêu đề) kèm lý do
            │                  🛑 DỪNG CHỜ NGƯỜI CHỌN góc/tiêu đề (với bài dài, chuỗi email, chiến dịch social)
            ▼
[3. Viết nháp (AI)]        -> Theo chế độ; đúng giọng văn; CTA rõ
            │
            ▼
[4. Tự kiểm tra]           -> Từ cấm, claim không có trong danh sách đã duyệt, giá sai, chính tả, độ dài theo kênh
            │
            ▼
[5. Người duyệt cuối]      -> 🛑 DỪNG CHỜ NGƯỜI QUYẾT: Duyệt / Sửa / Trả lại
            │
            ▼
[6. Lưu bản duyệt]         -> marketing/<YYYY-MM-DD>-<slug>/drafts/… (người dùng tự đăng/gửi hoặc duyệt riêng từng lần)
```

## Các chế độ

| Chế độ | Đầu ra |
|---|---|
| `program` | Chủ đề trụ cột, định dạng, kênh phân phối, lịch nội dung, KPI |
| `copy "<tài sản>"` | Landing page, mô tả sản phẩm, quảng cáo — 2–3 biến thể headline/CTA |
| `seo research "<chủ đề>"` | Cụm từ khoá, ý định tìm kiếm, bài cần viết, ưu tiên |
| `seo article "<từ khoá>"` | Bài viết: tiêu đề, meta, H2/H3, FAQ, liên kết nội bộ — bản nháp |
| `seo audit <url/repo>` | Lỗi kỹ thuật (title, meta, heading, schema, tốc độ, link gãy) + cách sửa |
| `email "<mục tiêu>"` | Email đơn hoặc chuỗi (onboarding, nuôi dưỡng, bỏ giỏ hàng): tiêu đề, preheader, thân, thời điểm gửi |
| `social "<chiến dịch>"` | Bài theo từng nền tảng (độ dài, hashtag, định dạng), lịch đăng đề xuất, brief ảnh/video |
| `youtube <url/transcript>` | Chuyển thể thành bài blog, thread, post, clip ngắn (gợi ý mốc thời gian) |
| `slides "<chủ đề>"` | Deck HTML: câu chuyện, số liệu có nguồn, kết luận/đề xuất |
| `hub` | Liệt kê/sắp xếp tài sản trong `marketing/` theo chiến dịch, kênh, trạng thái |

## Quy tắc vận hành bắt buộc

1. **Chỉ tạo bản nháp.** Không đăng mạng xã hội, không gửi email, không publish CMS khi chưa có duyệt riêng cho lần đó.
2. **Không dùng claim ngoài danh sách đã duyệt;** không cam kết tuyệt đối (100%, dứt điểm, số 1…) nếu không có nguồn.
3. **Giá, khuyến mãi, thời hạn phải khớp** với thông tin người dùng cung cấp.
4. **Không sao chép nội dung người khác;** chuyển thể YouTube chỉ với nội dung người dùng sở hữu hoặc được phép.

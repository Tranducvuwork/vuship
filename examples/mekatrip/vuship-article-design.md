# Thiết kế bài web (theme Mekatrip)

Theme in sẵn: tiêu đề (H1), ảnh đại diện làm hero, excerpt trên thẻ bài. Thân bài là HTML khối Gutenberg trong `web/<lang>.html`. Màu thương hiệu (dùng cho khối nổi bật nếu cần): ink `#173f42`, leaf `#547e5a`, sage `#dfe9dc`, gold `#e7b866`, cream `#f8f5ee`. Font hiển thị Playfair Display, thân DM Sans — theme đã lo, không chèn CSS/font riêng.

## Khung bài chuẩn (Travel Insight)

1. **Mở bài 2–3 câu**: trả lời ngay ý định tìm kiếm, có từ khoá chính trong 100 từ đầu.
2. **Hộp tóm tắt nhanh** (khối group nền sage): 3–5 gạch đầu dòng — thời điểm đẹp, số ngày gợi ý, chi phí tham khảo (chỉ từ facts), phù hợp với ai.
3. **4–7 mục H2**, mỗi mục 150–300 từ, H3 khi cần; xen 1 ảnh mỗi 2 mục.
4. **Lịch trình/bảng** (nếu là bài lịch trình): khối table hoặc danh sách theo ngày.
5. **Mẹo thực tế / lưu ý** (khối quote hoặc danh sách).
6. **FAQ 3–5 câu** (H2 "Câu hỏi thường gặp" + H3 từng câu) — RankMath tự nhận dạng.
7. **CTA cuối**: liên kết tới tour liên quan và trang Get Quote (lấy URL thật bằng `ap wp list --type mekatrip_tour` / `--type page`).

Độ dài mục tiêu: vi/en 1.200–1.800 từ, zh 2.000–3.000 ký tự. Tối thiểu 2 liên kết nội bộ, 1–2 liên kết ngoài tới nguồn chính thức.

## Mẫu khối Gutenberg

```html
<!-- wp:paragraph -->
<p>Đoạn mở bài…</p>
<!-- /wp:paragraph -->

<!-- wp:group {"style":{"color":{"background":"#dfe9dc"},"spacing":{"padding":{"top":"24px","bottom":"24px","left":"28px","right":"28px"}}}} -->
<div class="wp-block-group has-background" style="background-color:#dfe9dc;padding:24px 28px">
<!-- wp:heading {"level":3} --><h3 class="wp-block-heading">Tóm tắt nhanh</h3><!-- /wp:heading -->
<!-- wp:list --><ul class="wp-block-list"><li>…</li><li>…</li></ul><!-- /wp:list -->
</div>
<!-- /wp:group -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Thời điểm đẹp nhất</h2>
<!-- /wp:heading -->

<!-- wp:image {"sizeSlug":"large"} -->
<figure class="wp-block-image size-large"><img src="images/doi-hoa.webp" alt="Mô tả ảnh bằng ngôn ngữ của bài"/><figcaption class="wp-element-caption">Chú thích ngắn</figcaption></figure>
<!-- /wp:image -->

<!-- wp:quote -->
<blockquote class="wp-block-quote"><p>Mẹo: …</p></blockquote>
<!-- /wp:quote -->

<!-- wp:buttons -->
<div class="wp-block-buttons"><!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="https://mekatrip.com/get-quote/">Nhận báo giá tour</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons -->
```

Không dùng: `<h1>`, `<script>`, `<style>`, iframe (trừ nhúng YouTube của chính kênh), shortcode lạ.

## Ba ngôn ngữ

- **vi** viết trước, là bản gốc. **en** cho khách quốc tế (Âu/Mỹ/Úc): giọng tự tin, thực tế, giải thích bối cảnh văn hoá. **zh** (giản thể) cho khách Trung Quốc: câu ngắn, nhấn tiện ích (thanh toán, ăn uống, visa, hướng dẫn viên nói tiếng Trung nếu có trong facts).
- Chuyển ngữ theo ý, không dịch từng câu; từ khoá SEO nghiên cứu riêng cho từng ngôn ngữ (VD vi "hà giang mùa tam giác mạch", en "ha giang buckwheat flower season", zh "河江荞麦花季").
- Slug mỗi ngôn ngữ khác nhau, không dấu (zh dùng pinyin hoặc tiếng Anh).
- Link nội bộ trỏ tới bản cùng ngôn ngữ nếu có.

## Ảnh

| Ảnh | Kích thước | Ghi chú |
|---|---|---|
| Featured / hero | 1600×900 (≥1200 rộng), WebP ≤300KB | Phong cảnh rõ chủ thể, không chữ đè |
| Ảnh trong bài | 1200×800 WebP | 3–6 ảnh, tên file không dấu có từ khoá |
| Facebook | 1080×1350 (4:5) hoặc 1200×630 | Có thể có tiêu đề ngắn + logo |
| Thumbnail YouTube | 1280×720 JPG ≤2MB | Chữ to ≤5 từ, tương phản cao |

Tạo ảnh: `/vu-media image` (hoặc pipeline ảnh có sẵn trên máy). Ảnh AI không được giả làm ảnh thật của một địa điểm cụ thể theo cách gây hiểu nhầm (VD khách sạn đối tác) — ưu tiên ảnh thật của người dùng cho tour/khách sạn. Chuyển đổi/nén: `/vu-media process` (ffmpeg/imagemagick).

# Thiết kế bài web (dùng chung mọi dự án)

Đọc `vuship.json` của dự án trước: `brand`, `voice`, `audience`, `cta`, `colors`, `langs`, `post_type`.
Dự án có file `vuship-article-design.md` ở thư mục gốc → file đó **thay thế** phần "Khung bài" dưới đây (VD `examples/mekatrip/vuship-article-design.md` cho web du lịch).

Theme WordPress in sẵn tiêu đề (H1), ảnh đại diện, excerpt. Thân bài là HTML khối Gutenberg trong `web/<lang>.html`. Không chèn CSS/font riêng.

## Khung bài chuẩn

1. **Mở bài 2–3 câu**: trả lời ngay ý định tìm kiếm, từ khoá chính trong 100 từ đầu.
2. **Hộp tóm tắt nhanh** (khối group nền `colors.soft`): 3–5 gạch đầu dòng ý chính.
3. **4–7 mục H2**, mỗi mục 150–300 từ, H3 khi cần; 1 ảnh mỗi 2 mục.
4. **Bảng / danh sách bước** khi bài so sánh, hướng dẫn, lịch trình.
5. **Mẹo / lưu ý** (khối quote hoặc danh sách).
6. **FAQ 3–5 câu** (H2 "Câu hỏi thường gặp" + H3 từng câu).
7. **CTA cuối**: nút tới `cta.url` với nhãn `cta.label`, cộng 1–2 liên kết nội bộ tới sản phẩm/dịch vụ liên quan (lấy URL thật bằng `ap wp list`).

Độ dài: vi/en 1.000–1.800 từ (bài tin ngắn 600+), zh 2.000–3.000 ký tự. Tối thiểu 2 liên kết nội bộ, 1–2 liên kết ngoài tới nguồn chính thức.

## Mẫu khối Gutenberg

```html
<!-- wp:paragraph -->
<p>Đoạn mở bài…</p>
<!-- /wp:paragraph -->

<!-- wp:group {"style":{"color":{"background":"#f8f5ee"},"spacing":{"padding":{"top":"24px","bottom":"24px","left":"28px","right":"28px"}}}} -->
<div class="wp-block-group has-background" style="background-color:#f8f5ee;padding:24px 28px">
<!-- wp:heading {"level":3} --><h3 class="wp-block-heading">Tóm tắt nhanh</h3><!-- /wp:heading -->
<!-- wp:list --><ul class="wp-block-list"><li>…</li><li>…</li></ul><!-- /wp:list -->
</div>
<!-- /wp:group -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Mục chính</h2>
<!-- /wp:heading -->

<!-- wp:image {"sizeSlug":"large"} -->
<figure class="wp-block-image size-large"><img src="images/anh-1.webp" alt="Mô tả ảnh bằng ngôn ngữ của bài"/><figcaption class="wp-element-caption">Chú thích ngắn</figcaption></figure>
<!-- /wp:image -->

<!-- wp:buttons -->
<div class="wp-block-buttons"><!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="https://tenmien.com/lien-he/">Liên hệ ngay</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons -->
```

Thay màu nền, link và nhãn nút bằng `colors.soft`, `cta.url`, `cta.label` trong `vuship.json`. Ảnh dùng đường dẫn trong gói (`images/…`) — lúc đăng, engine tự tải lên Media Library và thay URL.

Không dùng: `<h1>`, `<script>`, `<style>`, iframe (trừ nhúng YouTube của chính kênh), shortcode lạ.

## Nhiều ngôn ngữ

- Ngôn ngữ đầu trong `langs` là bản gốc, viết trước.
- Chuyển ngữ theo ý, không dịch từng câu; từ khoá SEO nghiên cứu riêng cho từng ngôn ngữ; slug riêng, không dấu.
- Đa ngôn ngữ cần Polylang + cầu nối `vuship-bridge.php` (xem setup.md).

## Ảnh

| Ảnh | Kích thước | Ghi chú |
|---|---|---|
| Featured / hero | 1600×900 (≥1200 rộng), WebP ≤300KB | Rõ chủ thể, không chữ đè |
| Ảnh trong bài | 1200×800 WebP | 3–6 ảnh, tên file không dấu có từ khoá |
| Facebook | 1080×1350 (4:5) hoặc 1200×630 | Có thể có tiêu đề ngắn + logo |
| Thumbnail YouTube | 1280×720 JPG ≤2MB | Chữ to ≤5 từ, tương phản cao |

Ảnh AI không được giả làm ảnh thật của sản phẩm/địa điểm/khách hàng cụ thể theo cách gây hiểu nhầm — ưu tiên ảnh thật của người dùng cho sản phẩm.

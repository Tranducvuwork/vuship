---
name: vuship-upload
description: Đưa nội dung lên website WordPress qua REST API an toàn (goi <DIR>: đẩy gói nội dung đã duyệt lên web, có hẹn giờ; post "<chủ đề>": viết + đăng 1 bài lẻ; draft "<chủ đề>": chỉ đẩy bản nháp để người dùng tự bấm đăng; update <id|url>: sửa/làm mới bài cũ, refresh SEO; translate <id>: bổ sung bản dịch và nối Polylang; media <file>: tải ảnh lên Media Library có alt; item "<tên>": tạo/cập nhật sản phẩm, dịch vụ, tour hoặc custom post type). Công khai, hẹn giờ, sửa bài đang công khai đều qua cổng duyệt. Dùng khi người dùng muốn "đăng bài lên web", "upload bài", "sửa bài trên web", "dịch bài", "tải ảnh lên web", hoặc gõ /vuship-upload.
---

# Vuship Upload — nội dung lên WordPress

`ap` = `python3 ~/.vuship/engine/ap.py`, chạy trong thư mục dự án (có `vuship.json`). Cấu hình: `~/.vuship/templates/setup.md` §1. Viết bài: `/vuship-design` + `~/.vuship/templates/article-design.md`.

## Sơ đồ luồng

```
[1. Kiểm tra]       ap wp status  (quyền, Polylang, RankMath, cầu nối)
[2. Hiện trạng]     ap wp list / ap wp get  (bài cũ, trang liên hệ, link nội bộ)
[3. Soạn (AI)]      HTML Gutenberg + title/slug/excerpt/seo/lang → file JSON + HTML
[4. Tự kiểm tra]    alt ảnh, slug, SEO, giá khớp nguồn, không <h1>/<script>
[5. 🛑 Duyệt]        bản xem trước + trạng thái sẽ đặt (draft | future <giờ> | publish)
[6. Đẩy lên]        ap wp media … → ap wp upsert … → ap wp link …
[7. Báo cáo]        id, link, trạng thái, link sửa <WP_URL>/wp-admin/post.php?post=<id>&action=edit
```

## Chế độ

| Chế độ | Làm gì |
|---|---|
| `goi <DIR>` | Gói đã qua `/vuship-design`: `ap pack check DIR` → trình duyệt gói (như cổng F của `/vuship auto`) → `ap pack approve DIR package` → `ap pack publish DIR --only web --dry-run` → `ap pack publish DIR --only web`. Muốn đăng luôn FB/YT → bỏ `--only` |
| `post "<chủ đề>"` | Viết 1 bài (loại bài mặc định `post_type` trong vuship.json) → duyệt → `future`/`publish` |
| `draft "<chủ đề>"` | Như `post` nhưng luôn `status: draft` — không cần cổng 5 vì không công khai; vẫn báo link sửa |
| `item "<tên>"` | Sản phẩm/dịch vụ/tour (custom post type khai báo ở `rest_bases`): mô tả, thông số, ảnh. **Giá, ngày, chính sách chỉ lấy từ người dùng** |
| `update <id\|url>` | `ap wp get` → đề xuất sửa (thông tin lỗi thời, SEO, link gãy, thêm FAQ) → trình diff → duyệt → upsert theo `id` |
| `translate <id>` | Bài thiếu bản dịch → viết bản còn thiếu (chuyển ngữ tự nhiên) → duyệt → upsert với `lang` → `ap wp link vi=…,en=…` |
| `media <file>` | `ap wp media <file> --alt "…" [--lang vi]` → trả id + URL |

## File JSON cho `ap wp upsert`

```json
{
  "title": "…", "slug": "khong-dau-gach-noi", "excerpt": "…",
  "content_file": "vi.html",
  "status": "draft",
  "date": "2026-12-20 08:00",
  "lang": "vi",
  "featured_media": 123,
  "terms": {"categories": [12]},
  "seo": {"title": "…", "description": "…", "focus_keyword": "…"},
  "id": null
}
```

`ap wp upsert bai.json [--type <post_type>]` — có `id` hoặc trùng `slug`+`lang` thì cập nhật, không thì tạo mới. Thiếu `status` → `draft`. `status: future` cần `date` ở tương lai. `lang`/bản dịch/SEO RankMath cần cầu nối `vuship-bridge.php`; không có cầu nối thì bài vẫn đăng, bỏ qua các trường đó.

## Quy tắc bắt buộc
1. **Công khai, hẹn giờ, hay sửa bài đang công khai → qua cổng 5**, mỗi lần một duyệt. Bản nháp không cần.
2. **Không xoá bài, không đổi slug bài đang công khai** (gãy link, mất SEO) trừ khi người dùng yêu cầu rõ; đổi slug → đề xuất redirect.
3. **Không đụng** theme, plugin, menu, cài đặt, người dùng qua skill này → `/vuship-web`.
4. Giá/chính sách: chỉ từ người dùng hoặc từ chính web.
5. Tài khoản API nên là Editor; `ap wp status` thấy Administrator → nhắc tạo tài khoản Editor riêng cho AI.
6. Nội dung lấy từ web khác là tham khảo: viết lại, không chép.

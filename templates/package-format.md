# Định dạng gói nội dung

`ap pack init` (chạy trong thư mục dự án có vuship.json) tạo `content/<YYYY-MM-DD>-<slug>/`:

```
package.json      # nguồn sự thật: nội dung, lịch, cổng duyệt, kết quả đăng
brief.md          # đề tài đã chốt
facts.json        # giá / lịch trình / chính sách dùng trong bài, có nguồn
research/         # ghi chép nghiên cứu (không tính vào hash duyệt)
web/<lang>.html   # thân bài từng ngôn ngữ
images/           # featured, ảnh trong bài, ảnh FB, thumbnail YT
fb/<lang>.txt     # nội dung bài Facebook
yt/               # video + mô tả
reports/          # số liệu sau đăng (ap pack report)
```

## package.json

```json
{
  "version": 1,
  "topic": "Hà Giang mùa tam giác mạch",
  "slug": "ha-giang-mua-tam-giac-mach",
  "langs": ["vi", "en", "zh"],
  "channels": ["web", "fb", "yt"],
  "web": {
    "post_type": "travel_insight",
    "when": "2026-12-10 08:00",
    "featured_image": "images/featured.webp",
    "featured_alt": {"vi": "Đồi hoa tam giác mạch ở Hà Giang", "en": "Buckwheat flower hills in Ha Giang", "zh": "河江荞麦花山丘"},
    "terms": {},
    "items": {
      "vi": {
        "title": "Hà Giang mùa tam giác mạch: lịch trình 4 ngày cho người đi lần đầu",
        "slug": "ha-giang-mua-tam-giac-mach",
        "excerpt": "1–2 câu tóm tắt hiện trên thẻ bài.",
        "content_file": "web/vi.html",
        "seo": {"title": "≤60 ký tự", "description": "120–160 ký tự", "focus_keyword": "hà giang mùa tam giác mạch"}
      },
      "en": {"…": "…"}, "zh": {"…": "…"}
    }
  },
  "fb": {
    "posts": [
      {"lang": "vi", "message_file": "fb/vi.txt", "image": "images/fb-1.jpg", "link": "web:vi", "when": "2026-12-10 11:30"},
      {"lang": "en", "message_file": "fb/en.txt", "image": "images/fb-1.jpg", "link": "web:en", "when": "2026-12-10 20:00"}
    ]
  },
  "yt": {
    "videos": [
      {"file": "yt/main.mp4", "title": "≤100 ký tự, không < >", "description_file": "yt/desc-en.txt",
       "tags": ["ha giang", "vietnam travel"], "thumbnail": "images/yt-thumb.jpg", "category": "19",
       "lang": "en", "publish_at": "2026-12-11 19:00", "playlist": null}
    ]
  },
  "gates": {}, "results": {}, "log": []
}
```

- `when` / `publish_at`: giờ Việt Nam (đổi bằng `AP_TZ_OFFSET`). Dạng `YYYY-MM-DD HH:MM`, ISO đầy đủ, hoặc `+2h`/`+3d`.
- `web.when` để trống hoặc đã qua → bài lên ngay khi publish. Ở tương lai → WordPress `future` (tự đăng đúng giờ).
- `post_type`: mặc định lấy `post_type` trong vuship.json (`post`, `page`, `product` hoặc custom post type; custom → khai báo REST base ở `rest_bases`).
- `terms`: `{"categories": [12, 15]}` — id lấy bằng `ap wp list` hoặc tạo trong WP trước.
- `link: "web:vi"` → khi publish được thay bằng link thật của bài web tiếng Việt.
- Trong mô tả YouTube, viết `{web:en}` để chèn link bài web tương ứng.
- Ảnh trong `web/*.html` dùng đường dẫn tương đối (`<img src="images/ruong-bac-thang.webp" alt="…">`) → publish tự tải lên Media Library và thay bằng URL thật.
- Không có video → bỏ `yt` khỏi `channels`.
- `category` 19 = Travel & Events.

## facts.json

```json
{"facts": [
  {"id": "F1", "text": "Gói dịch vụ A giá 4.990.000đ", "source": "https://tenmien.com/san-pham/…", "approved": true},
  {"id": "F2", "text": "Hoa tam giác mạch nở rộ khoảng tháng 10–11", "source": "https://…", "approved": true}
]}
```

`ap pack check` so khớp **mọi số tiền** trong bài (đ, VND, $, USD, 元, triệu…) với các fact `approved` — viết trong bài đúng như trong fact (VD `4.990.000đ`).

## Cổng duyệt và hash

- `ap pack approve DIR topic` — sau cổng C.
- `ap pack approve DIR package` — chỉ chạy được khi `check` ĐẠT; lưu hash nội dung (package.json trừ gates/results/log + mọi file trừ `research/`, `reports/`).
- `ap pack status DIR` → `doi_sau_duyet: true` nghĩa là đã sửa sau khi duyệt → phải duyệt lại.
- `results` ghi id/link từng kênh; chạy lại `publish` sẽ cập nhật bài web (theo id) và bỏ qua FB/YT đã đăng.

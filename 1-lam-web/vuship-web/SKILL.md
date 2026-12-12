---
name: vuship-web
description: Làm website từ A→Z bằng AI kết hợp bộ Vubuild (new "<mô tả>": web mới — landing, web giới thiệu, shop, blog, theme WordPress — từ ý tưởng tới chạy thật; theme "<yêu cầu>": sửa/thêm tính năng theme WordPress rồi đóng gói zip; deploy: đưa web lên mạng; health / seo-audit / content-audit / security: kiểm tra và bảo trì web đang chạy; connect: nối web với bộ Vuship để đăng bài tự động). Dùng khi người dùng muốn "làm web", "vibe code website", "tạo landing page", "sửa theme", "web lỗi", "audit SEO", "deploy web", hoặc gõ /vuship-web.
---

# Vuship Web — làm web & bảo trì

`ap` = `python3 ~/.vuship/engine/ap.py`, chạy trong thư mục dự án. Quy trình code dựa trên Vubuild: `/vu-flow`, `/vu-brainstorm`, `/vu-plan`, `/vu-cook`, `/vu-frontend`, `/vu-backend`, `/vu-review`, `/vu-ship`, `/vu-devops`. Không thấy các skill `vu-*` → báo người dùng chạy lại `~/.vuship/install.sh` (gói Vuship có kèm Vubuild).

## Chế độ

| Chế độ | Làm gì |
|---|---|
| `new "<mô tả>"` | Web mới A→Z (bên dưới) |
| `theme "<yêu cầu>"` | Sửa theme WordPress có sẵn: `/vu-plan` (nếu nhiều file) → `/vu-cook` → `/vu-review` (`php -l`, escape `esc_html/esc_url/wp_kses_post`) → tăng `Version` trong `style.css` → `bash ~/.vuship/1-lam-web/vuship-web/scripts/build-theme-zip.sh <thư mục theme>` → người dùng tự upload (Appearance → Themes → Upload) |
| `deploy` | `/vu-ship` rồi `/vu-devops deploy` — **luôn hỏi trước khi deploy** |
| `health` | `ap doctor`; HTTPS/redirect; thời gian tải trang chủ + 3 trang chính (`curl -w %{time_total}`); lỗi 4xx/5xx |
| `seo-audit` | `/sitemap_index.xml` hoặc `/sitemap.xml`, `/robots.txt`; mẫu 20–50 URL: status, `<title>` ≤60, meta description, đúng 1 H1, alt ảnh, canonical, hreflang, link gãy, schema → báo cáo xếp ưu tiên |
| `content-audit` | `ap wp list` theo từng loại bài + ngôn ngữ: thiếu bản dịch, thiếu ảnh đại diện, thiếu SEO, bài mẫu còn sót, bài >12 tháng → việc cho `/vuship-upload update/translate` |
| `security` | Chỉ đọc từ bên ngoài: `/wp-json/wp/v2/users` có lộ tên đăng nhập, `xmlrpc.php`, phiên bản lộ trong HTML, header bảo mật, `debug.log` công khai → khuyến nghị; code theme → `/vu-security audit` |
| `connect` | Web đã chạy → `/vuship setup` để tạo `vuship.json` + cấu hình đăng bài |

## new "<mô tả>" — luồng bắt buộc

```
[1. Hiểu yêu cầu]   web cho ai, để họ làm gì (mua, gọi, đặt lịch, đọc), có nội dung/ảnh/logo chưa, tên miền/hosting
[2. Chọn loại]      🛑 người dùng chọn 1 trong 3 (kèm gợi ý của AI):
                     A. WordPress (tự đăng bài nhiều, nhiều người quản trị, cần plugin shop/SEO) → theme riêng
                     B. Web tĩnh / landing (nhanh, rẻ, ít cập nhật) → HTML/Astro/Next, host Vercel/Netlify/Cloudflare Pages
                     C. Web app (đăng nhập, dữ liệu, thanh toán) → /vu-backend + /vu-frontend
[3. Xây]            /vu-flow "<mô tả + loại đã chọn>" (brainstorm → plan → cook → review), giao diện: /vu-frontend design → build
[4. Xem thử]        chạy local, mở bằng trình duyệt, chụp màn hình desktop + mobile cho người dùng xem
[5. 🛑 Duyệt]        người dùng duyệt giao diện + nội dung
[6. Lên mạng]       A: zip theme (script trên) + hướng dẫn cài · B/C: /vu-ship → /vu-devops deploy (hỏi trước)
[7. Bảo mật]       /vu-security audit + deps trước khi lên mạng; /vuship-security setup cho repo
[8. Nối Vuship]     /vuship setup để đăng bài, fanpage, YouTube tự động
```

Theme WordPress mới nên có sẵn: custom post type cần thiết (đặt `show_in_rest => true` để đăng được qua API), trang liên hệ/CTA, khối Gutenberg cho bài viết, schema cơ bản, tương thích RankMath/Yoast + Polylang nếu đa ngôn ngữ. Theme `mekatrip` là ví dụ tham khảo nếu máy có.

## Quy tắc bắt buộc
1. **Web đang chạy mặc định chỉ đọc.** Thay đổi trên site thật chỉ sau 🛑 duyệt từng mục.
2. **Không cài/gỡ plugin, không đổi cài đặt, người dùng, DNS qua API**; không upload theme thay người dùng — chỉ tạo zip và hướng dẫn, nhắc sao lưu trước.
3. Deploy, mua tên miền/hosting, bật dịch vụ trả phí → hỏi trước, người dùng tự thanh toán.
4. Không quét/tấn công thử site không thuộc người dùng; không thử đăng nhập.
5. Zip theme không chứa `.claude/`, `content/`, `vuship.json`, `.env` (script đã loại).
6. Mọi phát hiện có bằng chứng (URL + trích đoạn ngắn, hoặc file:dòng).

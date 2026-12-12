# Cài đặt & cấu hình (làm 1 lần trên mỗi máy)

Mọi bí mật nằm ở `~/.config/content-autopilot/` của **từng máy** — không đưa vào thư mục dự án, không gửi qua chat.

```bash
mkdir -p ~/.config/content-autopilot && cp <thư mục skill>/references/env.example ~/.config/content-autopilot/.env && chmod 600 ~/.config/content-autopilot/.env
```

Mở file `.env` và điền theo 3 phần dưới. Kiểm tra: `python3 <thư mục skill>/scripts/ap.py doctor`.

## 1. WordPress (bắt buộc cho kênh web)

1. Đăng nhập WP bằng tài khoản có vai trò **Editor** (khuyên dùng, không cần Admin) → **Users → Profile → Application Passwords** → đặt tên "content-autopilot" → **Add New** → chép mật khẩu (dạng `abcd efgh …`).
2. Điền `WP_URL=https://mekatrip.com`, `WP_USER=<tên đăng nhập>`, `WP_APP_PASSWORD=<mật khẩu vừa tạo>`.
3. Cài **cầu nối** `wp-bridge/ap-bridge.php` (trong gói skill): chép vào `wp-content/mu-plugins/` qua hosting/FTP, hoặc nén zip rồi **Plugins → Add New → Upload**. Không có cầu nối thì bài vẫn đăng được nhưng không gán ngôn ngữ / nối bản dịch / ghi SEO RankMath.
4. **Languages → Settings → Custom post types and Taxonomies**: tick `Travel Insights`, `Tours`, `Travel Services`, `Tour Types` để Polylang dịch được.
5. Plugin bảo mật (Really Simple Security, Wordfence…) có thể chặn Application Password/REST → cho phép lại nếu `ap wp status` báo 401/403.
6. Thu hồi: xoá Application Password trong Profile là AI mất quyền ngay.

## 2. Facebook Page

1. Tạo app tại developers.facebook.com (loại Business), thêm sản phẩm **Facebook Login for Business**.
2. Dùng Graph API Explorer: chọn app → lấy User token với quyền `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `pages_read_user_content`, `pages_manage_engagement`, `read_insights` → đổi sang long-lived token → gọi `GET /me/accounts` lấy **Page access token** (long-lived, không hết hạn khi user token là long-lived).
3. Điền `FB_PAGE_ID`, `FB_PAGE_ACCESS_TOKEN`, (tuỳ chọn) `FB_GRAPH_VERSION=v23.0`.
4. Thu hồi: Cài đặt Page → Tích hợp doanh nghiệp → gỡ app.

Đã có token ở dự án khác (`FB_PAGE_ID`, `FB_PAGE_ACCESS_TOKEN` trong agent-team-affiliate / social-auto) → dùng lại nếu đúng Page Mekatrip.

## 3. YouTube

1. Google Cloud Console → tạo project → bật **YouTube Data API v3** (+ YouTube Analytics API nếu muốn báo cáo).
2. **OAuth consent screen** (External, thêm email của bạn vào Test users) → **Credentials → OAuth client ID → Desktop app** → tải JSON → lưu thành `~/.config/content-autopilot/youtube/client_secret.json`.
3. Chạy `python3 <thư mục skill>/scripts/ap.py yt auth` → trình duyệt mở → chọn **kênh Mekatrip** → token lưu ở `youtube/token.json`.
4. Đã có token từ `~/mmo/youtube/youtube_mcp/secrets` và đúng kênh → đặt `YT_SECRETS_DIR=<thư mục đó>` thay vì auth lại.
5. Dự án chưa audit → video upload qua API bị khoá riêng tư (xem `channel-playbook.md`).

## 4. Tuỳ chọn

- `AP_TZ_OFFSET=+07:00` múi giờ cho mọi giờ hẹn.
- Từ cấm riêng: `~/.config/content-autopilot/banned-words.txt` (cộng thêm vào danh sách trong skill).
- Đổi file cấu hình: `AP_ENV_FILE=/đường/dẫn/.env` (VD mỗi web một file).

# Cài đặt & cấu hình (làm 1 lần trên mỗi máy)

Mỗi dự án có 2 thứ:
- `vuship.json` trong thư mục dự án — thông tin công khai (tên, web, ngôn ngữ, giọng văn, CTA). Chia sẻ được.
- `~/.config/vuship/<tên>.env` trên **từng máy** — bí mật (mật khẩu, token). Không đưa vào thư mục dự án, không gửi qua chat.

Tạo cả hai bằng một lệnh, chạy trong thư mục dự án:

```bash
python3 ~/.vuship/engine/ap.py init --name ten-du-an --site-url https://tenmien.com --langs vi
```

Mở file `.env` vừa tạo và điền theo 3 phần dưới (kênh nào chưa dùng thì để trống). Kiểm tra: `python3 ~/.vuship/engine/ap.py doctor`.

## 1. WordPress (bắt buộc cho kênh web)

1. Đăng nhập WP bằng tài khoản có vai trò **Editor** (khuyên dùng, không cần Admin) → **Users → Profile → Application Passwords** → đặt tên "vuship" → **Add New** → chép mật khẩu (dạng `abcd efgh …`).
2. Điền `WP_URL=https://tenmien.com`, `WP_USER=<tên đăng nhập>`, `WP_APP_PASSWORD=<mật khẩu vừa tạo>`.
3. (Chỉ cần khi web đa ngôn ngữ Polylang hoặc muốn ghi SEO RankMath) Cài **cầu nối** `~/.vuship/engine/wp-bridge/vuship-bridge.php`: chép vào `wp-content/mu-plugins/` qua hosting/FTP, hoặc nén zip rồi **Plugins → Add New → Upload**. Không có cầu nối thì bài vẫn đăng được nhưng không gán ngôn ngữ / nối bản dịch / ghi SEO RankMath.
4. **Languages → Settings → Custom post types and Taxonomies**: tick các loại bài và phân loại riêng của web (VD Tours, Products) để Polylang dịch được.
5. Plugin bảo mật (Really Simple Security, Wordfence…) có thể chặn Application Password/REST → cho phép lại nếu `ap wp status` báo 401/403.
6. Thu hồi: xoá Application Password trong Profile là AI mất quyền ngay.

## 2. Facebook Page

1. Tạo app tại developers.facebook.com (loại Business), thêm sản phẩm **Facebook Login for Business**.
2. Dùng Graph API Explorer: chọn app → lấy User token với quyền `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `pages_read_user_content`, `pages_manage_engagement`, `read_insights` → đổi sang long-lived token → gọi `GET /me/accounts` lấy **Page access token** (long-lived, không hết hạn khi user token là long-lived).
3. Điền `FB_PAGE_ID`, `FB_PAGE_ACCESS_TOKEN`, (tuỳ chọn) `FB_GRAPH_VERSION=v24.0`.
4. Thu hồi: Cài đặt Page → Tích hợp doanh nghiệp → gỡ app.

Đã có token ở công cụ khác trên máy → dùng lại nếu đúng Page của dự án.

## 3. YouTube

1. Google Cloud Console → tạo project → bật **YouTube Data API v3** (+ YouTube Analytics API nếu muốn báo cáo).
2. **OAuth consent screen** (External, thêm email của bạn vào Test users) → **Credentials → OAuth client ID → Desktop app** → tải JSON → lưu thành `~/.config/vuship/<tên>/youtube/client_secret.json`.
3. Chạy `python3 ~/.vuship/engine/ap.py yt auth` trong thư mục dự án → trình duyệt mở → chọn **đúng kênh của dự án** → token lưu ở `youtube/token.json`.
4. Đã có `token.json` (google-auth) từ công cụ khác và đúng kênh → đặt `YT_SECRETS_DIR=<thư mục đó>` trong `.env` thay vì auth lại.
5. Dự án chưa audit → video upload qua API bị khoá riêng tư (xem `channel-playbook.md`).

## 4. Tuỳ chọn

- Múi giờ: `timezone` trong `vuship.json` (mặc định +07:00).
- Từ cấm riêng: `vuship-banned-words.txt` ở thư mục dự án, hoặc `~/.config/vuship/banned-words.txt` cho mọi dự án.
- Đổi file cấu hình: `AP_ENV_FILE=/đường/dẫn/.env` (VD mỗi web một file).

## 5. Tương thích bản cũ (mekatrip)

Máy đã có `~/.config/content-autopilot/.env` và chưa có `~/.config/vuship/<tên>.env` → engine tự dùng file cũ.
Web đang cài `ap-bridge.php` → để nguyên, `vuship-bridge.php` tự nhường; muốn chuyển hẳn thì xoá file cũ rồi chép file mới.

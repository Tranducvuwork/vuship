# Vuship — thiết kế (đã duyệt 2026-12-12)

## Mục đích
Một thư mục duy nhất, đưa cho người khác là dùng được: cài 1 lệnh, rồi gọi skill để làm từ A→Z
bốn việc: làm web, thiết kế bài, upload lên web, quản lý fanpage/YouTube. Tự động hết mức,
chỉ dừng ở cổng duyệt khi sắp công khai nội dung.

## Mục tiêu / không làm / tránh
- Mục tiêu: dùng chung cho mọi dự án (không gắn cứng mekatrip); mỗi dự án khai báo trong `vuship.json`.
- Không làm: tự đăng không qua người duyệt; quảng cáo trả tiền; cài plugin/đổi cài đặt WordPress thay người dùng.
- Tránh: bí mật (token, mật khẩu) nằm trong thư mục chia sẻ.

## Cách tiếp cận (đã chọn: 1)
1. **Bộ tổng quát + hồ sơ dự án** (chọn): engine `ap` lấy từ mekatrip, bỏ phần gắn cứng, đọc `vuship.json`.
2. Riêng cho mekatrip: nhanh nhưng không tái dùng cho dự án/ người khác.
3. Dịch vụ ngoài (Make/n8n/Postiz): ít code nhưng tốn phí, dữ liệu qua bên thứ ba, khó kiểm soát cổng duyệt.

## Cấu trúc
```
vuship/
  install.sh  pack.sh  README.md
  engine/                  ap.py + ap/ (wp, fb, yt, pack, qa) + wp-bridge/vuship-bridge.php
  templates/               vuship.json, env.example, article-design, channel-playbook, banned-words, setup, package-format
  0-bat-dau/vuship/        skill điều phối: help, setup, autopilot A→Z, calendar, auto (lịch chạy)
  1-lam-web/vuship-web/    build web A→Z qua vubuild; WordPress theme; deploy; bảo trì
  2-thiet-ke-bai/vuship-design/   gói nội dung: bài web, ảnh, SEO, bài FB, kịch bản/metadata YT
  3-upload-web/vuship-upload/     đẩy WordPress: post/draft/update/translate/media
  4-fanpage/vuship-fanpage/       Facebook Page: post/batch/comments/report
  4-fanpage/vuship-youtube/       YouTube: upload/shorts/metadata/comments/report
  examples/                hồ sơ mẫu (mekatrip)
```
- `install.sh`: symlink `~/.vuship` → thư mục này; symlink từng skill vào `~/.claude/skills/`; liên kết vubuild (thư mục bên cạnh hoặc `vendor/vubuild` trong gói zip).
- `pack.sh`: đóng gói zip để gửi người khác, kèm bản sao skill vubuild.
- Bí mật: `~/.config/vuship/<tên dự án>.env` (chmod 600); YouTube token: `~/.config/vuship/<tên>/youtube/`.
  Tương thích ngược: không có thì đọc `~/.config/content-autopilot/.env`.

## Thay đổi engine so với bản mekatrip
- Tìm `vuship.json` từ thư mục hiện tại đi lên (hoặc `VUSHIP_PROJECT`); mặc định ngôn ngữ, kênh, post type, múi giờ, REST base lấy từ đó.
- Lệnh mới `ap init` (tạo hồ sơ + file .env mẫu) và `ap profile`.
- Từ cấm: chung + `<dự án>/vuship-banned-words.txt`.
- Graph API mặc định v24.0 (đổi bằng `FB_GRAPH_VERSION`).
- Cầu nối WP: áp dụng cho mọi post type công khai có `show_in_rest`.

## Quyết định để người xây dựng
Lời văn từng SKILL.md, giá trị mặc định lịch đăng (lấy theo playbook hiện có).

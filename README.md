# Vuship — làm web, thiết kế bài, đăng web, quản lý Fanpage & YouTube bằng AI

Bộ skill cho **Claude Code**. Cài 1 lần, sau đó chỉ cần gọi skill là AI làm từ A→Z; bạn chỉ trả lời ở các bước duyệt trước khi nội dung được công khai.

## Thư mục theo chức năng

| Thư mục | Lệnh | Dùng để |
|---|---|---|
| `0-bat-dau/` | `/vuship` | Bắt đầu, cài dự án, chạy A→Z mọi kênh, lịch nội dung, việc hằng ngày |
| `1-lam-web/` | `/vuship-web` | Làm website từ đầu (vibe code qua Vubuild), sửa theme WordPress, deploy, kiểm tra/SEO |
| `2-thiet-ke-bai/` | `/vuship-design` | Thiết kế bài: bài web SEO, ảnh, bài + ảnh Facebook, kịch bản & thumbnail YouTube |
| `3-upload-web/` | `/vuship-upload` | Đưa bài lên WordPress: nháp, hẹn giờ, sửa, dịch, tải ảnh |
| `4-fanpage/` | `/vuship-fanpage` · `/vuship-youtube` | Fanpage Facebook và kênh YouTube: đăng/hẹn giờ, bình luận, báo cáo |
| `5-bao-mat/` | `/vuship-security` | Bảo mật: khoá file bí mật, chặn commit lộ token, checklist tài khoản, rà soát web, xử lý khi lộ token |
| `vubuild/` | `/vu-*` | 26 skill quy trình của Vubuild (làm web + app Android `/vu-android`) (brainstorm → plan → code → review → ship, có `/vu-security`) — được cài cùng |
| `engine/` | — | Bộ máy `ap` (Python, không cần cài thư viện) gọi WordPress / Facebook / YouTube API |
| `templates/` | — | Hướng dẫn cấu hình, khung bài, playbook kênh, từ cấm |
| `examples/` | — | Hồ sơ dự án mẫu (mekatrip – web du lịch 3 ngôn ngữ) |

## Cài đặt (mỗi máy 1 lần, ~2 phút)

1. Cài Claude Code (app Claude → tab Code, hoặc `npm i -g @anthropic-ai/claude-code`). Máy cần Python 3.9+ và git (macOS có sẵn).
2. Tải về một chỗ cố định rồi cài:

```bash
git clone https://github.com/Tranducvuwork/vuship.git ~/vuship
```

```bash
bash ~/vuship/install.sh
```

   (Hoặc giải nén `vuship-*.zip` nhận được vào `~/vuship` rồi chạy lệnh cài.)

3. Mở Claude Code **tại thư mục dự án** (thư mục web của bạn, hoặc một thư mục trống cho dự án mới) và gõ `/vuship setup`. AI sẽ tạo `vuship.json` (thông tin thương hiệu) và chỉ bạn điền file bí mật `~/.config/vuship/<tên>.env` (mật khẩu ứng dụng WordPress, token Fanpage, đăng nhập YouTube). Kênh nào chưa có thì bỏ trống.
4. Gõ `/vuship-security setup`: khoá quyền file bí mật, thêm `.gitignore`, cài git hook chặn commit lộ token, rồi đi qua checklist bảo vệ tài khoản WordPress / Facebook / Google.

## Dùng hằng ngày

| Gõ | Để |
|---|---|
| `/vuship auto "chủ đề"` | 1 chủ đề → bài web + ảnh + SEO + bài Facebook + video YouTube → bạn duyệt 2 lần → tự hẹn giờ đăng mọi kênh |
| `/vuship calendar 4w` | Lên lịch nội dung 4 tuần |
| `/vuship daily` | Soạn trả lời bình luận, báo cáo, nhắc việc cần duyệt |
| `/vuship-web new "landing page bán khoá học"` | Làm web mới từ A→Z |
| `/vuship-design fb "khuyến mãi cuối tuần"` | Thiết kế 1 bài + ảnh Fanpage |
| `/vuship-upload draft "chủ đề"` | Chỉ tạo bản nháp trên web để tự xem |
| `/vuship-fanpage batch 7` | Lên lịch Fanpage 7 ngày |
| `/vuship-youtube upload video.mp4` | Đăng video có SEO + thumbnail + hẹn giờ |

Nội dung mỗi lần làm nằm ở `content/<ngày>-<chủ-đề>/` trong thư mục dự án (bài, ảnh, lịch, kết quả đăng, số liệu).

## An toàn

- AI **không** đăng công khai, trả lời bình luận, xoá bài, cài plugin, chạy quảng cáo hay chi tiền khi bạn chưa duyệt. Duyệt xong mà nội dung bị sửa → phải duyệt lại.
- Bí mật chỉ nằm trong `~/.config/vuship/` trên máy bạn (quyền 600) — không nằm trong thư mục dự án, không gửi qua chat.
- `python3 ~/.vuship/engine/ap.py security scan` quét token/mật khẩu lọt (thêm `--history` để quét cả lịch sử git); git hook tự chặn commit có bí mật; `pack.sh` từ chối đóng gói nếu thấy bí mật.
- Lỡ lộ token → `/vuship-security incident`: thu hồi trước, rồi mới dọn.
- Thu hồi quyền AI: xoá Application Password trong WordPress, gỡ app khỏi Page, thu hồi quyền Google.

## Gửi cho người khác

```bash
bash ~/.vuship/pack.sh
```

Tạo `dist/vuship-YYYYMMDD.zip` (đã kèm Vubuild), hoặc gửi link repo GitHub. Người nhận giải nén → `bash install.sh` → `/vuship setup`.

## Cho người phát triển

- Test: `python3 -m unittest discover -s tests -v`
- Engine: `python3 ~/.vuship/engine/ap.py --help` (`profile`, `init`, `doctor`, `pack`, `wp`, `fb`, `yt`).
- Sửa file ở đây là Claude Code dùng bản mới ngay (skill được symlink vào `~/.claude/skills/`).
- Thiết kế: `docs/2026-12-12-vuship-design.md`.
- Sửa Vubuild ở bản gốc (thư mục `vubuild` cạnh `vuship`) rồi `bash scripts/sync-vubuild.sh` để chép vào đây.

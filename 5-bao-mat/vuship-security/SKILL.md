---
name: vuship-security
description: Thiết lập và kiểm tra bảo mật cho dự án Vuship và website (setup: khoá quyền file bí mật, .gitignore, cài git hook chặn commit lộ token; scan: quét token/mật khẩu trong file, file sắp commit, lịch sử git; accounts: checklist bảo vệ tài khoản WordPress, Facebook, Google/YouTube, GitHub; web: rà soát bảo mật website từ bên ngoài + code theme/app qua vu-security; incident: lỡ lộ token/mật khẩu — thu hồi, thay mới, dọn lịch sử). Dùng khi người dùng nói "bảo mật", "kiểm tra lộ token", "setup bảo mật", "web có an toàn không", "lỡ đẩy mật khẩu lên git", hoặc gõ /vuship-security.
---

# Vuship Security — bảo mật dự án & website

`ap` = `python3 ~/.vuship/engine/ap.py`, chạy trong thư mục dự án. Code/website: dùng thêm `/vu-security` (Vubuild: threat, audit, secrets, deps, red-team).

## Chế độ

| Chế độ | Làm gì |
|---|---|
| `setup` (mặc định) | `ap security check` → trình kết quả → `ap security check --fix` (quyền `.env` 600, thư mục cấu hình 700, thêm mẫu bí mật vào `.gitignore`, cài git hook) → chạy lại `check` tới khi ĐẠT → làm `accounts` |
| `scan` | `ap security scan` (file hiện tại) và `ap security scan --history` (lịch sử git). Có phát hiện → chuyển `incident` |
| `accounts` | Đi qua checklist bên dưới cùng người dùng, đánh dấu mục đã làm vào `security/checklist-<ngày>.md` trong dự án |
| `web` | Bên ngoài, chỉ đọc: `/vuship-web security` (lộ tên đăng nhập qua `/wp-json/wp/v2/users`, `xmlrpc.php`, phiên bản lộ, header bảo mật, `debug.log`, HTTPS). Code của dự án: `/vu-security audit`, `/vu-security deps`, `/vu-security secrets`. Gộp một báo cáo xếp mức: Nghiêm trọng / Cao / Trung bình / Thấp, mỗi mục có bằng chứng + cách sửa |
| `incident` | Lỡ lộ bí mật (bên dưới) |

## accounts — checklist

**WordPress**
- [ ] Tài khoản cho AI là **Editor**, không phải Administrator; Application Password đặt tên rõ ("vuship"), xoá cái không dùng.
- [ ] Admin bật 2FA (plugin Two Factor / Wordfence Login Security); đổi tên đăng nhập `admin` mặc định.
- [ ] Cập nhật WordPress, theme, plugin; xoá plugin/theme không dùng; có bản sao lưu tự động (hosting hoặc plugin) và đã thử khôi phục.
- [ ] Tắt XML-RPC nếu không dùng; ẩn danh sách user ở REST (`/wp-json/wp/v2/users`) bằng plugin bảo mật.

**Facebook Page**
- [ ] Tài khoản quản trị Page bật 2FA; chỉ người cần mới có quyền trên Page (Meta Business Suite → Cài đặt → Quyền truy cập).
- [ ] App chỉ xin quyền cần (`pages_manage_posts`, `pages_read_engagement`, `pages_manage_engagement`, `pages_read_user_content`, `read_insights`); gỡ app cũ ở Cài đặt Page → Tích hợp doanh nghiệp.

**Google / YouTube**
- [ ] Tài khoản Google bật xác minh 2 bước; kênh có ít nhất 2 người quản lý (tránh mất kênh).
- [ ] OAuth client chỉ ở dạng Desktop app, `client_secret.json` + `token.json` nằm trong `~/.config/vuship/<tên>/youtube/`; thu hồi quyền cũ tại myaccount.google.com → Bảo mật → Ứng dụng bên thứ ba.

**GitHub / máy tính**
- [ ] GitHub bật 2FA; repo bật Secret scanning + Push protection (Settings → Code security).
- [ ] `ap security check` ĐẠT trên mọi dự án; ổ đĩa máy được mã hoá (FileVault), máy có mật khẩu khoá màn hình.

## incident — lỡ lộ bí mật

1. **Thu hồi ngay** trên nền tảng gốc (quan trọng hơn xoá khỏi git — bản đã lộ coi như bị lấy):
   WordPress: Users → Profile → xoá Application Password · Facebook: tạo lại Page token / gỡ app · Google: xoá OAuth client hoặc thu hồi token, tạo client mới · GitHub/OpenAI/Anthropic…: revoke key trong trang quản lý.
2. Tạo giá trị mới, ghi vào `~/.config/vuship/<tên>.env`, chạy `ap doctor`.
3. Gỡ khỏi code: chuyển sang biến môi trường/`.env`, commit sửa.
4. Lịch sử git còn bản cũ: báo người dùng các lựa chọn (`git filter-repo`, BFG) — **đây là ghi đè lịch sử, cần force-push; chỉ làm khi người dùng đồng ý rõ ràng**, và chỉ sau khi đã thu hồi ở bước 1.
5. Xem nhật ký hoạt động (WordPress, Facebook, Google) trong khoảng thời gian bị lộ; báo người dùng thứ gì bất thường.

## Quy tắc bắt buộc
1. **Không in, không hỏi, không ghi** giá trị bí mật vào chat, file dự án hay báo cáo — chỉ dạng che (`ap security` tự che).
2. Không tự đổi cài đặt tài khoản, quyền, 2FA, plugin trên site thật — hướng dẫn người dùng tự làm.
3. Không force-push, không ghi đè lịch sử git khi chưa được người dùng đồng ý cho đúng lần đó.
4. Chỉ rà soát hệ thống của người dùng; không quét/tấn công site khác.
5. Không tắt hook hay bỏ qua kiểm tra (`--no-verify`) để commit cho nhanh.

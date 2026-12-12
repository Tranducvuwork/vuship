# Bảo mật

## Báo lỗ hổng
Đừng mở issue công khai. Dùng **Security → Report a vulnerability** (GitHub private vulnerability reporting) của repo này, mô tả cách tái hiện và ảnh hưởng.

## Nguyên tắc của Vuship
- Repo không chứa bí mật. Token/mật khẩu chỉ nằm ở `~/.config/vuship/` trên máy người dùng (quyền 600).
- Mọi commit nên qua git hook `ap security hook` (chặn token, mật khẩu, file `.env`, `token.json`, khoá riêng).
- AI không đăng công khai, không trả lời bình luận, không xoá, không đổi cài đặt khi người dùng chưa duyệt.
- Lỡ lộ bí mật: thu hồi ngay trên nền tảng gốc rồi mới dọn lịch sử git (xem `5-bao-mat/vuship-security/SKILL.md`, mục incident).

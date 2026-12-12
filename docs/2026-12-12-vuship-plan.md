# Vuship Implementation Plan

> Thực hiện trực tiếp (native) trong phiên 2026-12-12.

**Goal:** Bộ skill vuship dùng chung, chia theo chức năng, cài bằng 1 lệnh.
**Architecture:** Engine `ap` (Python 3.9+, thư viện chuẩn) lấy từ mekatrip, đọc hồ sơ `vuship.json`; 6 skill markdown gọi `python3 ~/.vuship/engine/ap.py`.
**Spec:** docs/2026-12-12-vuship-design.md

## Global Constraints
- Python 3.9+, chỉ thư viện chuẩn. Không bí mật trong repo. Mọi lần công khai qua cổng duyệt.
- Lệnh chuẩn trong skill: `python3 ~/.vuship/engine/ap.py …`

## Review Focus
1. Chạy `ap` ngoài thư mục dự án (không có vuship.json) → vẫn chạy được với mặc định, báo rõ chưa có hồ sơ.
2. Máy cũ chỉ có `~/.config/content-autopilot/.env` → vẫn đọc được.
3. `install.sh` chạy lại nhiều lần → không lỗi, không nhân đôi symlink.
4. Không có vubuild → install báo, skill vẫn chạy phần đăng bài.
5. `pack.sh` không được đóng gói file `.env`/token.

### Task 1: Engine tổng quát
Files: engine/ (copy từ mekatrip content-autopilot/scripts + wp-bridge), sửa common.py (profile(), ENV_FILE, CONFIG_DIR), cli.py (mặc định từ hồ sơ, `init`, `profile`), wp.py (rest_bases từ hồ sơ), qa.py (từ cấm), fb.py (v24.0), bridge (mọi post type công khai).
Test: tests/test_profile.py — tìm hồ sơ đi lên thư mục cha; thứ tự file .env; `ap init` tạo hồ sơ + .env chmod 600; `ap pack init` lấy langs/post_type từ hồ sơ; `ap doctor` không lỗi khi thiếu cấu hình.

### Task 2: Templates + 6 skill + README theo chức năng
Files: templates/*, 0-bat-dau/vuship, 1-lam-web/vuship-web, 2-thiet-ke-bai/vuship-design, 3-upload-web/vuship-upload, 4-fanpage/vuship-fanpage, 4-fanpage/vuship-youtube, examples/mekatrip/vuship.json, README.md.
Kiểm: frontmatter hợp lệ (name trùng tên thư mục, có description).

### Task 3: install.sh + pack.sh
Test: chạy install 2 lần với HOME tạm → symlink đúng; pack.sh → zip có vendor/vubuild, không có .env.

### Task 4: Cài thật + kiểm tra
Chạy install.sh trên máy, `ap doctor`, `ap profile` trong examples/mekatrip, commit.

---
name: vu-devops
description: Hạ tầng, Git/GitHub và bí mật an toàn (infra: Docker, CI/CD, cloud, monitoring; git: commit/branch/rebase có bảo vệ; github: issue, PR, release, Actions qua gh; worktree: tách công việc song song bằng git worktree; vault: quản lý secrets/.env an toàn; deploy: triển khai dự án đã sẵn sàng). Mọi thao tác ra bên ngoài hoặc khó hoàn tác đều phải hỏi trước.
---

# Vubuild DevOps — Hạ tầng, Git, Secrets

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Khảo sát]              -> Nền tảng deploy, CI hiện có, Dockerfile, IaC, nhánh, remote, trạng thái git
            │
            ▼
[2. Kế hoạch thay đổi]     -> Lệnh/thay đổi sẽ chạy + ảnh hưởng + cách hoàn tác
            │                  🛑 DỪNG CHỜ NGƯỜI DUYỆT với: push, force, xoá nhánh, đổi CI, deploy, đổi hạ tầng
            ▼
[3. Chạy thử khô]          -> --dry-run / plan / diff khi công cụ hỗ trợ
            │
            ▼
[4. Thực hiện]             -> Từng bước, dừng ngay khi lỗi; không "sửa nhanh" bằng cách tắt kiểm tra
            │
            ▼
[5. Xác minh & Báo cáo]    -> Trạng thái sau thay đổi, link (PR, run CI, URL deploy), cách rollback
```

## Các chế độ

| Chế độ | Trọng tâm |
|---|---|
| `infra` | Dockerfile, docker-compose, CI/CD (GitHub Actions…), cloud, logging/monitoring, chi phí |
| `git` | Commit chuẩn, tạo nhánh, rebase/merge, giải conflict, khôi phục nhầm lẫn |
| `github` | Issue, PR, review comment, release, chạy lại Actions — dùng `gh` |
| `worktree` | Tạo/xoá worktree để làm song song nhiều nhánh không đụng nhau |
| `vault` | Kiểm tra secrets lọt vào repo, chuyển sang biến môi trường, `.env.example`, `.gitignore` |
| `deploy` | Triển khai bằng lệnh/nền tảng có sẵn của dự án; kiểm tra health sau deploy |

## Quy tắc vận hành bắt buộc

1. **Không force-push, không push thẳng main, không xoá nhánh/tag, không merge PR** trừ khi người dùng yêu cầu rõ cho đúng lần đó.
2. **Không bao giờ in, commit hoặc gửi giá trị secrets.** Chỉ nhắc tên biến. Phát hiện secrets trong git history → cảnh báo, đề xuất xoay khoá.
3. **Không tắt kiểm tra bảo mật, không bỏ qua hook (`--no-verify`)** để cho qua.
4. **Deploy production** luôn hỏi lại ngay trước khi chạy, kèm cách rollback.

---
name: vu-plan
description: Tạo implementation roadmap theo phase (Đọc contract -> Khảo sát code & nghiên cứu -> Chia phase có dependency/file/test -> Tự phản biện red-team -> Người duyệt plan -> Lưu plan.md cho vu-cook). Dùng khi feature, refactor hoặc bug fix cần nhiều phase, phải phối hợp nhiều file/interface/test. Dừng trước khi code.
---

# Vubuild Plan — Lập kế hoạch triển khai

Skill này tạo **plan bền vững** mà `/vu-cook` có thể thực thi. **Không viết code production.**

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Đọc đầu vào]            -> Delivery Contract (nếu có) hoặc yêu cầu của người dùng
            │
            ▼
[2. Khảo sát & Nghiên cứu]  -> Map file liên quan, interface, test, dependency; tra docs nếu cần
            │
            ▼
[3. Chia phase (AI)]        -> Mỗi phase: mục tiêu, file đụng tới, test, tiêu chí xong, dependency
            │
            ▼
[4. Red-team (AI)]          -> Tự phản biện: rủi ro, edge case, compatibility, rollback
            │
            ▼
[5. Người duyệt plan]       -> DỪNG CHỜ NGƯỜI DUYỆT: Duyệt / Sửa / Làm lại
            │
            ▼
[6. Lưu plan]               -> plans/<YYYY-MM-DD>-<slug>/plan.md  (status: approved)
```

## Quy tắc vận hành bắt buộc

1. **Không dùng khi:** outcome/hướng đi chưa rõ (→ `/vu-brainstorm` trước); việc nhỏ, rủi ro thấp, đã đủ yêu cầu (→ `/vu-cook --fast`).
2. **Mỗi phase phải độc lập kiểm chứng được** — có ít nhất một test hoặc check cụ thể chứng minh phase đã xong.
3. **Mẫu plan.md bắt buộc:**
   ```
   # Plan: <tên>
   Status: draft | approved
   Contract: <đường dẫn contract nếu có>
   Mode: normal | hard | tdd

   ## Phase N — <tên phase>
   Goal:          <kết quả>
   Files:         <danh sách file sẽ đụng>
   Depends on:    <phase trước>
   Tests:         <test sẽ viết/chạy>
   Done when:     <tiêu chí>

   ## Risks & Rollback
   ## Out of scope
   ```
4. **Tuyệt đối không bắt đầu code** và không đổi `Status: approved` khi người dùng chưa duyệt ở Bước 5.
5. **Kết thúc bằng handoff:** `Bước tiếp theo: /vu-cook @plans/<...>/plan.md`.

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `--hard` | Phân tích rủi ro sâu: migration, bảo mật, hiệu năng, rollback |
| `--tdd` | Mỗi phase bắt đầu bằng test fail; tiêu chí nghiệm thu lấy từ test |
| `--parallel` | Tách phase thành các luồng độc lập (không đụng chung file) |
| `red-team <path>` | Chỉ phản biện một plan có sẵn |
| `validate <path>` | Kiểm tra plan có sẵn có đủ mục và thực thi được không |

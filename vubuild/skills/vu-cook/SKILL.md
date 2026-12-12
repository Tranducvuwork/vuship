---
name: vu-cook
description: Triển khai công việc đã được duyệt (Đọc plan hoặc yêu cầu rõ -> Code từng phase -> Test tập trung sau mỗi phase -> Tự review diff -> Báo cáo handoff). Dùng khi đã có plan được duyệt, hoặc với --fast cho thay đổi nhỏ, phạm vi rõ, rủi ro thấp. Không dùng để debug bug chưa rõ nguyên nhân.
---

# Vubuild Cook — Triển khai

Skill này biến plan đã duyệt (hoặc yêu cầu nhỏ đã rõ) thành code đã được test.

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Đọc đầu vào]            -> @plan.md (Status: approved)  HOẶC  yêu cầu rõ + --fast
            │
            ▼
[2. Code từng phase (AI)]   -> Chỉ đụng file trong phạm vi plan; tái sử dụng code/component sẵn có
            │
            ▼
[3. Test sau mỗi phase]     -> Chạy test/lint/typecheck liên quan; fail thì sửa trước khi sang phase sau
            │                  (--interactive: DỪNG CHỜ NGƯỜI XEM sau mỗi phase)
            ▼
[4. Tự review diff (AI)]    -> Đối chiếu diff với plan + acceptance criteria; xoá code thừa
            │
            ▼
[5. Handoff]                -> Báo cáo theo mẫu, đề xuất /vu-review
```

## Quy tắc vận hành bắt buộc

1. **Không dùng khi:** outcome chưa rõ (→ `/vu-brainstorm` → `/vu-plan`); đang debug (→ `/vu-debug-fix`); chỉ cần test/review (→ `/vu-review`).
2. **Plan là hợp đồng:** nếu phát hiện cần làm ngoài plan (file mới ngoài phạm vi, đổi interface, cài package), **DỪNG và hỏi người dùng** trước khi làm.
3. **Không tự cài package, không commit, không push, không deploy** trừ khi người dùng nói rõ trong yêu cầu. Việc giao hàng thuộc `/vu-ship`.
4. **Không báo "xong" khi test còn fail.** Nếu không chạy được test, nói rõ lý do và những gì chưa được kiểm chứng.
5. **Mẫu handoff bắt buộc:**
   ```
   Đã làm:             <tóm tắt thay đổi theo phase>
   File thay đổi:      <danh sách>
   Kiểm tra:           <lệnh đã chạy → pass/fail>
   Ngoài phạm vi:      <việc phát hiện nhưng chưa làm>
   Chưa kiểm chứng:    <nếu có>
   Bước tiếp theo:     /vu-review
   ```

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `--fast` | Bỏ qua plan file cho việc nhỏ; vẫn giữ test + tự review |
| `--tdd` | Viết test fail trước, rồi code cho pass |
| `--interactive` | Dừng sau mỗi phase để người dùng xem |
| `--parallel` | Giao các phase độc lập cho subagent chạy song song |

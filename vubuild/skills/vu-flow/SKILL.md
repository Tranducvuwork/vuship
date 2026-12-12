---
name: vu-flow
description: Chạy TOÀN BỘ flow A→Z trong một lệnh, chuẩn Human-in-the-Loop (Phân loại yêu cầu -> Khám phá & chọn hướng -> Lập plan -> Triển khai -> Debug nếu lỗi -> Test & review độc lập -> Ship PR/deploy -> Marketing ra mắt nếu cần -> Đo lường & báo cáo tổng). Tự gọi lần lượt vu-brainstorm, vu-plan, vu-cook, vu-debug-fix, vu-review, vu-ship, vu-marketing và chỉ dừng ở các cổng duyệt. Dùng khi người dùng muốn "làm hết từ đầu đến cuối", "all flow", "full flow", hoặc gõ /vu-flow.
---

# Vubuild Flow — All-in-one A→Z

Skill này là **nhạc trưởng**: tự đi qua mọi phase của Vubuild Kit theo đúng thứ tự, thực hiện từng phase theo quy tắc trong `SKILL.md` của skill tương ứng (đọc file `~/.claude/skills/vu-<tên>/SKILL.md` khi tới phase đó), và **chỉ dừng ở các cổng duyệt (🛑)**.

## Sơ đồ flow A→Z

```
[A. Phân loại (AI)]            -> Engineer | Marketing | Launch (cả hai) | Debug ; đánh giá rủi ro: Quick / Classic / Hard
            │
            ▼
[B. Khám phá & chọn hướng]     -> vu-brainstorm   (bỏ qua nếu hướng đi đã rõ hoặc Quick)
            │                     🛑 Cổng 1: người chọn phương án
            ▼
[C. Lập kế hoạch]              -> vu-plan          (bỏ qua nếu Quick)
            │                     🛑 Cổng 2: người duyệt plan
            ▼
[D. Triển khai]                -> vu-cook          (Quick dùng --fast)
            │
            ├── Test fail / lỗi lạ? ──► [D'. vu-debug-fix] ──► quay lại D
            ▼
[E. Kiểm thử & Review]         -> vu-review        (tự sửa mục Nghiêm trọng, tối đa 2 vòng, rồi review lại)
            │                     🛑 Cổng 3: người xem kết luận + quyết định các mục còn lại
            ▼
[F. Giao hàng]                 -> vu-ship          🛑 Cổng 4: duyệt push/PR   🛑 Cổng 5: duyệt deploy (nếu có)
            │
            ▼
[G. Marketing ra mắt]          -> vu-marketing     (chỉ khi loại Marketing/Launch)
            │                     🛑 Cổng 6: duyệt nội dung trước khi đăng / chi tiền / gửi email
            ▼
[H. Đo lường & Báo cáo tổng]   -> So sánh baseline (nếu có), ghi flow-report.md, đề xuất việc tiếp theo
```

## Bảng lộ trình theo loại yêu cầu

| Loại | Các phase chạy |
|---|---|
| Engineer · Quick | A → D(--fast) → E → F |
| Engineer · Classic | A → B → C → D → E → F |
| Engineer · Hard (auth, thanh toán, migration, hạ tầng) | A → B → C(--hard --tdd) → D(--tdd) → E(--security) → F |
| Debug | A → D'(vu-debug-fix) → E → F |
| Marketing | A → G (đủ 4 phase của vu-marketing) → H |
| Launch | A → Shared Contract (vu-launch) → G(research, plan) → B → C → D → E → F → G(content) → H |

## Skill chuyên môn được gọi trong từng phase

| Phase | Gọi thêm khi yêu cầu thuộc lĩnh vực |
|---|---|
| A Phân loại | `/vu-ask` (sowat, advise) nếu cần chọn ưu tiên; `/vu-project` (bootstrap, issue) nếu dự án mới / bắt đầu từ issue |
| B Khám phá | `/vu-research-docs` (research, seek), `/vu-security threat` nếu nhạy cảm |
| C Plan | `/vu-test predict`, `/vu-diagram` để minh hoạ kiến trúc |
| D Triển khai | `/vu-frontend` (UI), `/vu-backend` (API, DB, auth, payment), `/vu-agents` (MCP, skill, agent), `/vu-media` (ảnh, video, 3D), `/vu-devops` (infra, CI) |
| E Review | `/vu-test`, `/vu-security`, `/vu-frontend ux` |
| F Ship | `/vu-devops` (git, github, deploy, vault) |
| G Marketing | `/vu-mkt-strategy` → `/vu-campaign` → `/vu-content` + `/vu-media` |
| H Báo cáo | `/vu-cro-analytics`, `/vu-research-docs` (docs, journal, retro), `/vu-project handoff` |

## Quy tắc vận hành bắt buộc

1. **Bước A luôn trình bày lộ trình trước khi chạy:**
   ```
   Loại: <Engineer | Marketing | Launch | Debug>   Mức: <Quick | Classic | Hard>
   Lộ trình: A → … → H
   Cổng duyệt sẽ dừng: <danh sách>
   ```
   🛑 Chờ người dùng gõ "OK" (hoặc chỉnh) rồi mới chạy. Với `--auto`, bỏ qua điểm dừng này.
2. **Không bao giờ bỏ qua cổng duyệt 🛑**, kể cả với `--auto`. Riêng các cổng 4, 5, 6 (push, deploy, đăng/chi tiền) là hành động ra bên ngoài: luôn hỏi lại ở đúng lúc đó.
3. **Giữa các phase, ghi handoff ngắn** vào `plans/<YYYY-MM-DD>-<slug>/flow-log.md`:
   ```
   ## Phase <X> — <tên>
   Đầu ra & vị trí:
   Quyết định / thay đổi:
   Kiểm tra pass/fail:
   Giả định mới:
   Phase tiếp theo & input:
   ```
4. **Vòng lặp an toàn:** D ↔ D' và E tự sửa tối đa **2 vòng**. Quá 2 vòng vẫn fail → dừng, báo rõ lỗi, hỏi người dùng hướng xử lý.
5. **Phạm vi bị đổi giữa chừng** (cần file/interface/package ngoài plan) → dừng, cập nhật plan, quay lại 🛑 Cổng 2.
6. **Người dùng có thể nhảy cóc:** "bỏ qua brainstorm", "dừng sau plan", "không ship" → tuân theo và ghi lại vào flow-log.
7. **Báo cáo tổng (Phase H)** lưu `plans/<...>/flow-report.md` và tóm tắt trong chat:
   ```
   Yêu cầu:          <gốc>
   Lộ trình đã chạy: <A → … → H>
   Kết quả:          <thay đổi, PR, deploy URL, nội dung đã duyệt>
   Kiểm tra:         <test/review cuối cùng>
   Còn mở:           <rủi ro, việc chưa làm, việc chưa kiểm chứng>
   Đề xuất tiếp:     <skill + input>
   ```

## Checklist hoàn thành

- [ ] Lộ trình khớp với mức rủi ro thực tế
- [ ] Code nằm trong plan đã duyệt
- [ ] Test và review pass trên diff cuối cùng
- [ ] Compatibility, migration, rollback đã xử lý (nếu có)
- [ ] Mọi push / deploy / đăng / chi tiền đều đã được người dùng duyệt
- [ ] Claim marketing khớp với sản phẩm thực tế (nếu có)

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `--auto` | Không dừng ở bước trình bày lộ trình; vẫn dừng ở mọi cổng 🛑 |
| `--until <phase>` | Dừng sau phase chỉ định, ví dụ `--until plan` |
| `--no-ship` | Không chạy phase F |
| `--marketing` / `--launch` | Ép loại yêu cầu thay vì tự phân loại |

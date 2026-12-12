---
name: vu-agents
description: Xây và điều phối AI agent, skill, MCP (mcp: xây MCP server; skill: tạo/sửa/audit skill; dogfood: cải thiện skill từ bằng chứng phiên làm việc; orchestrate: chia việc cho nhiều subagent có kiểm chứng; team: phối hợp nhiều phiên song song; browser: tự động hoá trình duyệt; adk: agent Google ADK Python; goal: chuẩn bị việc dài hơi; context: thiết kế ngữ cảnh/CLAUDE.md; folder: quy ước cho từng thư mục con; find: tìm skill phù hợp).
---

# Vubuild Agents — Agent, Skill, MCP, Điều phối

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Mục tiêu]              -> Agent/skill/MCP này giải quyết việc gì, cho ai, đầu vào–đầu ra là gì
            │
            ▼
[2. Thiết kế]              -> Tool + schema, quyền hạn tối thiểu, điểm dừng duyệt, cách đo thành công
            │                  🛑 DỪNG CHỜ NGƯỜI DUYỆT thiết kế (với mcp, skill mới, orchestrate lớn)
            ▼
[3. Xây (AI)]              -> Theo bảng chế độ
            │
            ▼
[4. Thử thật]              -> Chạy trên 2–3 tình huống thật; ghi lại chỗ agent làm sai
            │
            ▼
[5. Cải thiện & Bàn giao]  -> Sửa mô tả/hướng dẫn theo lỗi quan sát được; hướng dẫn cài đặt
```

## Các chế độ

| Chế độ | Việc làm |
|---|---|
| `mcp "<dịch vụ>"` | MCP server (TypeScript/Python): tool có schema, lỗi rõ ràng, không lộ secrets, có test |
| `skill "<việc>"` | Skill mới trong `skills/<tên>/SKILL.md` theo format Vubuild (frontmatter, sơ đồ luồng, quy tắc, tuỳ chọn) |
| `skill audit <tên>` | Kiểm tra skill: mô tả có kích hoạt đúng không, bước mơ hồ, thiếu điểm dừng |
| `dogfood` | Đọc phiên vừa làm: skill nào bị hiểu sai/thiếu bước → đề xuất sửa cụ thể |
| `orchestrate "<việc lớn>"` | Chia thành việc độc lập → giao subagent → kiểm chứng kết quả từng việc → hợp nhất |
| `team` | Chia việc cho nhiều phiên song song, mỗi phiên một nhóm file riêng (worktree) |
| `browser "<nhiệm vụ>"` | Tự động hoá trình duyệt cho việc lặp lại; không đăng nhập hộ, không vượt CAPTCHA |
| `adk` | Agent bằng Google ADK (Python): tool, eval, chạy local |
| `goal "<việc dài>"` | Chuẩn bị trước việc dài: mục tiêu, tiêu chí xong, điểm kiểm tra, file ngữ cảnh |
| `context` | Viết/rút gọn CLAUDE.md: lệnh build/test, quy ước, cạm bẫy — ngắn, có thể kiểm chứng |
| `folder <đường dẫn>` | CLAUDE.md riêng cho thư mục con có quy ước khác |
| `find "<nhu cầu>"` | Tìm skill/plugin/MCP đã có trước khi tự xây |

## Quy tắc vận hành bắt buộc

1. **Quyền tối thiểu.** Tool chỉ làm đúng việc cần; hành động phá huỷ/ra bên ngoài phải có bước xác nhận.
2. **Skill mới phải có điểm dừng duyệt** trước mọi việc tốn tiền, đăng tải, xoá hoặc deploy.
3. **Subagent không được tin mặc định:** kiểm tra lại kết quả (diff, test) trước khi báo xong.
4. **`find` trước khi xây** — tránh làm lại thứ đã có.

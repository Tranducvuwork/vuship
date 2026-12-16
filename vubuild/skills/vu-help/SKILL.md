---
name: vu-help
description: Bộ định tuyến của Vubuild Kit — đọc yêu cầu của người dùng, đánh giá độ rõ và rủi ro, rồi chọn đúng skill vu-* và đúng chế độ (Quick / Classic / Debug / Marketing / Launch). Dùng khi người dùng chưa biết bắt đầu từ đâu, hỏi "dùng skill nào", hoặc gõ /vu-help.
---

# Vubuild Kit — Chọn Skill phù hợp

Skill này **không viết code, không sửa file**. Nó chỉ đọc yêu cầu, chọn lộ trình và đưa ra lệnh gọi skill tiếp theo kèm input chính xác.

## Sơ đồ chọn lộ trình

```
[Yêu cầu của người dùng]
            │
            ▼
   Có lỗi / bug / test fail? ──Có──► [vu-debug-fix]
            │ Không
            ▼
   Là việc marketing (nghiên cứu, copy, SEO, email, social, đo lường)? ──Có──► [vu-marketing]
            │ Không
            ▼
   Cần cả sản phẩm + marketing (ra mắt tính năng)? ──Có──► [vu-launch]
            │ Không
            ▼
   Outcome / hướng đi đã rõ chưa? ──Chưa──► [vu-brainstorm]
            │ Rõ
            ▼
   Nhỏ, ít file, rủi ro thấp? ──Có──► [vu-cook --fast]   (Quick)
            │ Không
            ▼
   [vu-plan] → [vu-cook] → [vu-review] → [vu-ship]        (Classic)
```

## Bảng tra nhanh

| Tôi muốn… | Skill |
|---|---|
| Làm hết từ đầu đến cuối (all flow) | `/vu-flow` |
| Chưa rõ làm gì, cần chọn hướng | `/vu-brainstorm` |
| Lập kế hoạch nhiều phase | `/vu-plan` |
| Code theo plan đã duyệt / việc nhỏ đã rõ | `/vu-cook` |
| Debug bug chưa rõ nguyên nhân, rồi sửa | `/vu-debug-fix` |
| Chạy test + review code trước khi giao | `/vu-review` |
| Commit, push, mở PR, deploy | `/vu-ship` |
| Nghiên cứu → kế hoạch → nội dung → đo lường marketing | `/vu-marketing` |
| Ra mắt tính năng (sản phẩm + marketing) | `/vu-launch` |
| Hỏi, tư vấn, chọn ưu tiên, tóm tắt | `/vu-ask` |
| Giao diện web/mobile, landing page | `/vu-frontend` |
| App Android (Kotlin/Compose), UI/UX Material 3, gắn quảng cáo AdMob, lên CH Play | `/vu-android` |
| Review UI/UX app Android, làm app đẹp hơn, nên thêm tính năng gì | `/vu-android review` → `/vu-android polish` |
| Lên kế hoạch tổng cho app (sản phẩm + marketing + ads), xử lý yêu cầu cập nhật | `/vu-android roadmap` · `/vu-android update` |
| API, database, đăng nhập, thanh toán, Shopify | `/vu-backend` |
| Git, GitHub, CI/CD, Docker, deploy, secrets | `/vu-devops` |
| Bảo mật, threat model, quét secrets/dependency | `/vu-security` |
| Viết/cải thiện test, edge case, test UI | `/vu-test` |
| Nghiên cứu kỹ thuật, tài liệu, ADR, retro | `/vu-research-docs` |
| Sơ đồ, bản đồ hệ thống, trang trưng bày | `/vu-diagram` |
| MCP server, skill, agent, điều phối subagent | `/vu-agents` |
| Dự án mới, sắp xếp file, issue → plan, handoff | `/vu-project` |
| Ảnh, logo, video, âm thanh, 3D | `/vu-media` |
| Nghiên cứu thị trường, đối thủ, giá, thương hiệu | `/vu-mkt-strategy` |
| Chiến dịch, quảng cáo, affiliate, referral | `/vu-campaign` |

> "Quảng cáo" có 2 nghĩa: **chạy quảng cáo kéo khách** (trả tiền cho Google/Meta) → `/vu-campaign`; **đặt quảng cáo trong app để kiếm tiền** (AdMob banner, interstitial, rewarded) → `/vu-android ads`.
| Copy, SEO, email, social, slides | `/vu-content` |
| Đo lường, A/B test, tối ưu form/onboarding | `/vu-cro-analytics` |

## Quy tắc vận hành

1. **Hỏi tối đa 3 câu** nếu thiếu thông tin quyết định lộ trình (outcome, phạm vi, rủi ro). Không hỏi những gì có thể tự đọc từ repo.
2. **Trả lời theo mẫu cố định:**
   ```
   Lộ trình: <Quick | Classic | Debug | Marketing | Launch>
   Lý do: <1–2 câu>
   Bước tiếp theo: /vu-<skill> "<input đầy đủ>"
   Các bước sau: <chuỗi skill còn lại>
   ```
3. Nếu người dùng đồng ý, chuyển sang thực hiện skill tiếp theo ngay trong phiên.

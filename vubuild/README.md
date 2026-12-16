# Vubuild — quy trình làm web cho Claude Code

26 skill quy trình (Engineer + Marketing, có làm app Android), chuẩn Human-in-the-Loop, tiếng Việt. `install.sh` của Vuship tự cài các skill này; `/vuship-web` và `/vuship-security` dùng chúng.

## Skill có sẵn

| Lệnh | Việc làm |
|---|---|
| `/vu-flow` | **All-in-one A→Z**: tự chạy hết các phase, chỉ dừng ở cổng duyệt |
| `/vu-help` | Chọn skill / lộ trình phù hợp với yêu cầu |
| `/vu-brainstorm` | Chọn hướng đi → Delivery Contract |
| `/vu-plan` | Lập kế hoạch theo phase → `plans/.../plan.md` |
| `/vu-cook` | Triển khai plan đã duyệt (`--fast` cho việc nhỏ) |
| `/vu-debug-fix` | Chứng minh root cause → regression test → sửa |
| `/vu-review` | Chạy test + review rủi ro → SẴN SÀNG / CẦN SỬA |
| `/vu-ship` | Commit, push, mở PR, deploy (luôn hỏi trước) |
| `/vu-marketing` | Nghiên cứu → kế hoạch → nội dung nháp → đo lường |
| `/vu-launch` | Ra mắt tính năng: sản phẩm + marketing |

### Skill chuyên môn — Engineer

| Lệnh | Chế độ |
|---|---|
| `/vu-ask` | ask · advise · sowat · bro · sumup · watzup · level · think |
| `/vu-frontend` | design · build · style · ux · perf · mobile · page · webmcp |
| `/vu-android` | roadmap · update · new · build · ui · review · polish · ads · perf · test · release (Kotlin/Compose, Material 3, AdMob) |
| `/vu-backend` | api · db · framework · auth · payment · shopify · agentize |
| `/vu-devops` | infra · git · github · worktree · vault · deploy |
| `/vu-security` | threat · audit · secrets · deps · red-team · intel |
| `/vu-test` | run · create · update · audit · optimize · ui · scenario · predict · loop |
| `/vu-research-docs` | research · brief · seek · docs · interview · journal · retro · llms · mintlify · bundle · graph |
| `/vu-diagram` | mermaid · excalidraw · map · graph · preview · showcase |
| `/vu-agents` | mcp · skill · dogfood · orchestrate · team · browser · adk · goal · context · folder · find |
| `/vu-project` | bootstrap · organize · issue · kanban · progress · handoff · port |
| `/vu-media` | image · logo · identity · thumbnail · video · motion · audio · 3d · shader · process · analyze |

### Skill chuyên môn — Marketing

| Lệnh | Chế độ |
|---|---|
| `/vu-mkt-strategy` | init · research · competitor · pricing · brand · ideas · psychology · free-tool · creative · plan |
| `/vu-campaign` | campaign · launch · ads · ads-ops · affiliate · referral · playbook |
| `/vu-content` | program · copy · seo · email · social · youtube · slides · hub |
| `/vu-cro-analytics` | analytics · dashboard · ab-test · form-cro · onboarding-cro · gamification |

Cách gọi chế độ: `/vu-frontend design "trang chủ cho quán cà phê"`, `/vu-content seo article "máy lọc nước"`.

## Lộ trình

| Tình huống | Chuỗi skill |
|---|---|
| Làm hết từ đầu đến cuối | `/vu-flow "mô tả yêu cầu"` |
| Quick — việc nhỏ, rõ | `/vu-cook --fast` → `/vu-review` |
| Classic — nhiều file, có rủi ro | `/vu-brainstorm` → `/vu-plan` → `/vu-cook` → `/vu-review` → `/vu-ship` |
| Debug | `/vu-debug-fix` → `/vu-review` → `/vu-ship` |
| Marketing | `/vu-marketing` |
| Ra mắt tính năng | `/vu-launch` |

## Cập nhật từ bản gốc

Bản gốc của tác giả nằm ở thư mục `vubuild` cạnh `vuship`. Sửa ở bản gốc rồi chép vào đây:

```bash
bash scripts/sync-vubuild.sh
```

Skill ngoài dùng kèm `/vu-android` (Android & AdMob chính thức của Google, ui-ux-pro-max) — tải/cập nhật:

```bash
bash vubuild/scripts/sync-google-skills.sh
```

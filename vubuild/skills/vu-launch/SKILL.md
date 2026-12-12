---
name: vu-launch
description: Ra mắt tính năng phối hợp Sản phẩm + Marketing (Thống nhất Shared Contract -> Marketing nghiên cứu & handoff -> Engineer brainstorm/plan/cook/review & trả release evidence -> Marketing đối chiếu claim với bản phát hành -> Người duyệt đăng/chi tiền/deploy -> Đo lường sau ra mắt). Dùng khi một tính năng mới cần cả code lẫn chiến dịch ra mắt.
---

# Vubuild Launch — Cross-Kit Sản phẩm + Marketing

Skill này điều phối `/vu-marketing` và chuỗi engineer (`/vu-brainstorm` → `/vu-plan` → `/vu-cook` → `/vu-review` → `/vu-ship`) quanh một **Shared Contract** chung.

## Sơ đồ luồng 5 phase bắt buộc

```
[0. Shared Contract]          -> DỪNG CHỜ NGƯỜI DUYỆT bảng contract chung (xem mẫu dưới)
            │
            ▼
[1. Bằng chứng thị trường]    -> /vu-marketing research → plan  ──► Handoff Marketing → Engineer
            │
            ▼
[2. Thay đổi sản phẩm]        -> (/vu-brainstorm) → /vu-plan → /vu-cook → /vu-review  ──► Handoff Engineer → Marketing
            │
            ▼
[3. Thực thi ra mắt]          -> /vu-marketing content: đối chiếu MỌI claim với release evidence
            │
            ▼
[3b. Người duyệt ra mắt]      -> DỪNG CHỜ NGƯỜI QUYẾT: merge / deploy / đăng / chi tiền — từng việc có owner
            │
            ▼
[4. Ra mắt & Học]             -> /vu-marketing measure; lỗi kỹ thuật → /vu-debug-fix; cơ hội funnel → /vu-marketing
```

## Mẫu Shared Contract (bắt buộc ở Phase 0)

| Mục | Nội dung |
|---|---|
| Outcome | Hành vi sản phẩm + kết quả thị trường mong đợi |
| Audience | Phân khúc, nhu cầu, đối tượng loại trừ |
| Scope | Thay đổi sản phẩm, tài sản nội dung, kênh, non-goals |
| Timing | Khung thời gian, dependency, deadline |
| Evidence | Nguồn sản phẩm, khách hàng, thị trường, kỹ thuật |
| Measurement | Baseline sản phẩm + marketing, KPI thành công |
| Authority | Ai duyệt scope, merge, deploy, đăng bài, chi tiền |

## Quy tắc vận hành bắt buộc

1. **Handoff Marketing → Engineer phải có:** vấn đề của audience + claim đã chấp nhận; hành vi sản phẩm mong muốn + non-goals; yêu cầu tài sản, thời gian, KPI; dependency, câu hỏi mở, người duyệt.
2. **Handoff Engineer → Marketing phải có:** hành vi đã triển khai + giới hạn đã biết; thay đổi người dùng thấy được + ảnh chụp/demo; bằng chứng test + ràng buộc rollout + rollback; **mọi claim mà bản triển khai KHÔNG còn hỗ trợ**.
3. **Không đăng claim nào vượt quá release evidence.** Nếu sản phẩm đổi so với kế hoạch, sửa nội dung trước khi trình duyệt.
4. **Mỗi hành động ra bên ngoài** (merge, deploy, đăng, gửi email, chạy ads) **cần người dùng duyệt riêng** ở Bước 3b.
5. **Checklist hoàn thành:**
   - [ ] Hành vi sản phẩm và claim ra mắt khớp nhau
   - [ ] Test, review, readiness gate đã pass
   - [ ] Nội dung ra mắt và định nghĩa đo lường đã được duyệt
   - [ ] Deploy / đăng / chi tiền có owner rõ ràng
   - [ ] Rủi ro mở, điều kiện rollback, quyết định sau ra mắt đã ghi lại

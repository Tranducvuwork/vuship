# Tư duy kế hoạch vòng đời app: Sản phẩm · Marketing · Quảng cáo · Cập nhật

Một app không phải "làm xong là xong". Nó là **một vòng lặp**: làm → ra mắt → kéo người dùng → kiếm tiền → nghe phản hồi → cập nhật → lại kéo người dùng.
Dùng cho chế độ `roadmap` (lên kế hoạch tổng) và `update` (xử lý yêu cầu cập nhật, ra bản mới).

```
                 ┌────────────── APP-PLAN.md (một nguồn sự thật) ──────────────┐
                 │  Mục tiêu · Người dùng · 3 việc chính · Cách kiếm tiền · KPI   │
                 └───────────────────────────────┬──────────────────────────────┘
                                                 │
   ┌──────────────┐   ┌──────────────┐   ┌───────┴──────┐   ┌──────────────┐
   │ 1. SẢN PHẨM  │──►│ 2. MARKETING │──►│ 3. KIẾM TIỀN │──►│ 4. PHẢN HỒI  │
   │ /vu-android  │   │ ASO, nội dung│   │ ads trong app│   │ review, lỗi, │
   │ build/polish │   │ quảng cáo UA │   │ premium      │   │ số liệu, yêu │
   └──────▲───────┘   └──────────────┘   └──────────────┘   │ cầu cập nhật │
          │                                                  └──────┬───────┘
          └──────────── BACKLOG.md → chọn → bản phát hành ◄─────────┘
```

**Nguyên tắc gốc:** mọi quyết định (thêm tính năng, chạy quảng cáo, tăng tần suất ads) phải trả lời được: *nó giúp KPI nào trong APP-PLAN.md, và có làm hỏng chỉ số bảo vệ nào không?*

---

## 1. APP-PLAN.md — làm đầu tiên, sửa khi học được điều mới

Lưu ở gốc repo app. Ngắn, 1 trang:

```markdown
# APP-PLAN — <Tên app>   (cập nhật: <ngày>)

## Vì sao app này tồn tại
Người dùng: <ai, ở đâu, đang dùng gì thay thế>
Vấn đề: <1 câu>     Lời hứa: <1 câu — cũng là câu đầu mô tả CH Play>

## 3 việc chính (mọi thứ khác là phụ)
1. ...  2. ...  3. ...

## Kiếm tiền
Mô hình: <ads / premium / ads + gỡ ads / subscription>
Ads ở đâu: <tóm tắt bản đồ ads đã duyệt — chi tiết ở ads-placement.md>

## Chỉ số
Chỉ số chính (North Star): <ví dụ: số người hoàn thành việc chính mỗi tuần>
Mục tiêu 90 ngày: cài đặt <x>, D1 <x>%, D7 <x>%, rating ≥ <x>, ARPDAU <x>
Chỉ số bảo vệ (không được tụt): D7 retention, rating, tỉ lệ crash < 1%, ANR < 0.47%

## Giai đoạn hiện tại: <0 Kiểm chứng | 1 MVP | 2 Ra mắt | 3 Tăng trưởng | 4 Tối ưu>
## Không làm (để giữ tập trung)
- ...
```

Chỉ số Android vitals: Google Play coi app "tệ" khi user-perceived crash rate ≥ 1.09% hoặc ANR rate ≥ 0.47% — vượt ngưỡng là bị giảm hiển thị trên store. Giữ thấp hơn nhiều.

---

## 2. Năm giai đoạn — mỗi giai đoạn làm gì ở cả 4 mảng

| Giai đoạn | Sản phẩm | Marketing | Kiếm tiền | Phản hồi | Cổng sang giai đoạn sau |
|---|---|---|---|---|---|
| **0. Kiểm chứng** (1–2 tuần) | Chưa code; phác 3 màn chính | Nghiên cứu nhu cầu, từ khoá CH Play, 3–5 đối thủ, đọc review 1–2 sao của họ (`/vu-mkt-strategy research`, `competitor`) | Xem đối thủ kiếm tiền thế nào | — | Có nhu cầu thật + điểm khác biệt rõ |
| **1. MVP** (2–6 tuần) | Chỉ 3 việc chính, chạy mượt, đẹp vừa đủ (`new`, `build`, `polish`) | Chuẩn bị store listing, icon, ảnh chụp (`/vu-content`, `/vu-media`) | **Thiết kế** bản đồ ads + consent nhưng có thể bật muộn | Gắn Crashlytics/Analytics + in-app feedback | Người thử dùng hoàn thành việc chính không cần hướng dẫn |
| **2. Ra mắt** | Kiểm thử kín → bản production, staged rollout (`release`) | ASO, trang web/landing, bài fanpage/YouTube giới thiệu (`/vuship-design`, `/vuship-fanpage`, `/vuship-youtube`) | Bật banner + rewarded nhẹ | Đọc **mọi** review tuần đầu, trả lời từng cái | Crash < 1%, rating ≥ 4.0, D1 đạt mục tiêu |
| **3. Tăng trưởng** | Cập nhật đều 2 tuần/lần theo BACKLOG | Nội dung đều đặn; thử quảng cáo kéo người dùng (Google App Campaigns, Meta) với ngân sách nhỏ (`/vu-campaign ads`) | Thêm interstitial ở điểm chuyển cảnh, gói gỡ ads | Phân loại yêu cầu hàng tuần | Chi phí/cài đặt (CPI) < doanh thu/người dùng (LTV) |
| **4. Tối ưu** | Tính năng giữ chân (widget, thông báo thông minh), màn lớn | Tăng ngân sách kênh có lãi, ASO A/B test (Store listing experiments) | A/B tần suất/vị trí ads, mediation | Theo dõi xu hướng review, churn | Lặp |

**Thứ tự quan trọng:** đừng chạy quảng cáo kéo người dùng (tốn tiền) trước khi D1/D7 retention đạt — đổ tiền vào cái xô thủng. Đừng tăng ads trước khi app được yêu thích — rating tụt khó kéo lại.

**Tài khoản Play cá nhân mới:** Google yêu cầu kiểm thử kín với tối thiểu 12 người thử liên tục 14 ngày trước khi được phát hành production (kiểm tra lại quy định hiện hành trong Play Console). Đưa vào kế hoạch giai đoạn 2 ngay từ đầu.

---

## 3. Yêu cầu cập nhật — gom, phân loại, chọn

### Nguồn (gom hàng tuần vào BACKLOG.md)

| Nguồn | Lấy ở đâu | Thường là |
|---|---|---|
| Review CH Play | Play Console → Ratings and reviews | Lỗi, thiếu tính năng, ghét quảng cáo |
| Phản hồi trong app / email / fanpage | Form feedback, inbox, bình luận (`/vuship-fanpage comments`) | Yêu cầu tính năng |
| Crash & ANR | Play Console Android vitals, Crashlytics | Lỗi phải sửa |
| Số liệu | Analytics: phễu việc chính, màn bị bỏ, retention | UX cần sửa |
| Doanh thu ads | AdMob: eCPM, show rate, fill rate | Tối ưu ads |
| Chính sách & nền tảng | Email Play Console, hạn targetSdk hằng năm, thay đổi chính sách AdMob | **Bắt buộc**, có hạn chót |
| Đối thủ | Tính năng mới của đối thủ, review của họ | Cơ hội |

### Mẫu mỗi mục trong BACKLOG.md

```markdown
| ID | Loại | Mô tả | Nguồn & bằng chứng | Ảnh hưởng KPI | Phạm vi (bao nhiêu % người dùng) | Công sức S/M/L | Điểm | Trạng thái |
```

Loại: `chính sách` · `lỗi` · `hiệu năng` · `UX` · `tính năng` · `ads` · `marketing`.

### Thứ tự ưu tiên (luật cứng trước, điểm sau)

1. **Chính sách / hạn chót của Google** (targetSdk, Data safety, vi phạm ads) — luôn đầu tiên, có ngày.
2. **Crash, ANR, mất dữ liệu** chạm > 0.5% người dùng.
3. **Phần còn lại chấm điểm:** `Điểm = Tác động (1–3) × Phạm vi (1–3) ÷ Công sức (S=1, M=2, L=3)`.
   - Tác động 3 = trực tiếp tăng chỉ số chính hoặc retention; 1 = đẹp hơn chút.
   - Yêu cầu chỉ 1 người xin → Phạm vi 1, trừ khi số liệu cho thấy nhiều người gặp.
4. **Lọc qua APP-PLAN:** không phục vụ 3 việc chính và nằm trong mục "Không làm" → từ chối lịch sự (trả lời review cảm ơn + giải thích).
5. Yêu cầu "bớt quảng cáo" lặp lại nhiều → không phải tính năng, là tín hiệu **ads quá dày**: xem lại tần suất trong Remote Config trước khi làm gì khác.

---

## 4. Nhịp phát hành (release train)

```
Tuần 1: Thứ 2 chọn mục từ BACKLOG (🛑 người duyệt danh sách) → build/polish
Tuần 2: đóng băng tính năng giữa tuần → /vu-review → bản internal test → closed test
        → production staged rollout 10% → theo dõi 48h crash/ANR/review → 50% → 100%
Song song: viết "Có gì mới" + nội dung marketing cho bản mới
```

- Mỗi bản phát hành **≤ 3 thay đổi chính** + sửa lỗi. Dễ đo cái gì làm thay đổi số liệu.
- Ads thay đổi bằng **Remote Config**, không cần ra bản mới; nhưng **không** đổi ads cùng lúc với thay đổi UX lớn (không biết cái nào làm số tụt).
- Staged rollout: crash tăng hoặc rating tụt → **dừng rollout** (halt) trong Play Console, sửa, ra bản vá.
- Ghi lại mỗi bản: versionName, thay đổi, chỉ số trước/sau 7 ngày → `CHANGELOG.md`.

### Mỗi bản cập nhật = một lần marketing

| Việc | Skill |
|---|---|
| "Có gì mới" trên CH Play (≤ 500 ký tự, nói lợi ích không nói kỹ thuật) | `/vu-content copy` |
| Ảnh chụp/feature graphic mới nếu UI đổi | `/vu-media` |
| Bài fanpage + Shorts giới thiệu tính năng mới | `/vuship-design goi`, `/vuship-fanpage post`, `/vuship-youtube shorts` |
| Trả lời các review đã xin tính năng đó: "Đã có trong bản x.y" | thủ công, người dùng duyệt nội dung |
| Thông báo trong app (màn "Có gì mới" một lần) | `/vu-android build` |

Trả lời review xin tính năng khi đã làm xong thường kéo rating lên — người dùng hay sửa sao.

---

## 5. Cân bằng Marketing ↔ Ads ↔ Trải nghiệm

| Tình huống | Đọc số | Làm gì |
|---|---|---|
| Cài nhiều, D1 thấp | Onboarding/ấn tượng đầu kém | `review` → `polish` onboarding; **tạm dừng** quảng cáo UA |
| D7 ổn, ít cài | Store listing/ASO yếu | `/vu-content` ASO, A/B store listing, nội dung |
| ARPDAU tăng, D7 giảm | Ads quá dày | Giảm tần suất interstitial; tính lại LTV = ARPDAU × số ngày người dùng ở lại |
| Rating tụt, review nói "quảng cáo" | Ads khó chịu | Xem bản đồ ads; thêm/quảng bá gói gỡ ads |
| CPI > LTV | Quảng cáo UA lỗ | Dừng kênh đó, cải thiện retention/kiếm tiền trước |
| Crash/ANR tăng sau bản mới | Lỗi bản mới | Halt rollout, `/vu-debug-fix`, bản vá |

Mọi việc **tiêu tiền** (chạy UA, tăng ngân sách) và **bật ad unit thật / phát hành** đều dừng chờ người dùng duyệt.

---

## 6. Nhịp làm việc

| Khi nào | Làm gì | Skill |
|---|---|---|
| Hàng ngày (tuần đầu ra mắt) | Đọc review + crash, trả lời review | — |
| Hàng tuần | Gom nguồn → cập nhật BACKLOG → chọn mục cho bản tiếp | `/vu-android update` |
| 2 tuần | Ra bản mới + marketing đi kèm | `/vu-android release` → `/vu-ship` |
| Hàng tháng | So KPI với APP-PLAN, xem đối thủ, A/B ads/store listing | `/vu-cro-analytics`, `/vu-android review` |
| Hàng quý | Sửa APP-PLAN: giai đoạn, mục tiêu 90 ngày, "Không làm" | `/vu-android roadmap` |
| Hằng năm (thường hạn ~tháng 8) | Nâng targetSdk theo yêu cầu Google Play | `agp-9-upgrade`, `release` |

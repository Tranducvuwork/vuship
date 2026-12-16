---
name: vu-android
description: Làm app Android native (Kotlin + Jetpack Compose) và đặt quảng cáo hợp lý (roadmap: kế hoạch vòng đời app — sản phẩm, marketing, ads, cập nhật; update: gom review/lỗi/yêu cầu → ưu tiên → bản phát hành kèm marketing; new: dựng app mới; build: màn hình/tính năng; ui: hướng thiết kế & audit Material 3; review: review UI/UX cả app — chấm điểm, so đối thủ, gợi ý nên thêm gì; polish: làm đẹp màn hình, ảnh trước/sau; ads: kế hoạch đặt AdMob — định dạng, vị trí, tần suất, consent — rồi tích hợp; perf: ANR, jank, khởi động chậm; test: unit/UI test; release: lên Google Play, rà chính sách). Dùng khi người dùng nói "app Android", "Compose", "Kotlin", "AdMob", "gắn quảng cáo vào app", "review app", "app xấu", "làm UI đẹp hơn", "nên thêm tính năng gì", "lên CH Play", "kế hoạch app", "người dùng xin tính năng", "ra bản cập nhật". Bật ad unit thật, phát hành lên Play phải được người dùng duyệt riêng.
---

# Vubuild Android — App Android & Quảng cáo trong app

## Sơ đồ luồng 7 bước bắt buộc

```
[1. Đọc ngữ cảnh]          -> Gradle/AGP, minSdk/targetSdk, Compose hay XML, kiến trúc, DI, navigation, theme, SDK quảng cáo sẵn có
            │
            ▼
[2. Hướng UI/UX (AI)]      -> Màn hình chính, luồng người dùng, M3 tokens, layout theo window size class
            │                  🛑 DỪNG CHỜ NGƯỜI CHỌN hướng (bỏ qua nếu đã có mockup/design system)
            ▼
[3. Kế hoạch quảng cáo]    -> Chỉ khi app có ads: bản đồ vị trí đặt ads + tần suất + consent (references/ads-placement.md)
            │                  🛑 DỪNG CHỜ NGƯỜI DUYỆT bản đồ ads trước khi code
            ▼
[4. Xây (AI)]              -> Code theo stack hiện có; state hoisting; loading/empty/error; ads dùng TEST ad unit ID
            │
            ▼
[5. Chạy & kiểm tra]       -> ./gradlew assembleDebug + lint + test; chạy emulator: điện thoại + tablet/foldable,
            │                  dark mode, font scale 200%, TalkBack, xoay màn hình; xem logcat
            ▼
[6. Audit]                 -> Checklist M3 (references/android-ux-m3.md) + checklist chính sách ads
            │                  + checklist đặt tên (references/coding-style.md §7) → Pass/Partial/Fail
            │
            ▼
[7. Handoff]               -> Ảnh chụp, file thay đổi, kết quả audit, việc người dùng phải tự làm
                               (ad unit thật, app-ads.txt, Data safety, ký app) → /vu-review → /vu-ship
```

## Các chế độ

| Chế độ | Dùng khi | Đầu ra |
|---|---|---|
| `roadmap` | Bắt đầu app mới, hoặc mỗi quý | `APP-PLAN.md` (mục tiêu, 3 việc chính, cách kiếm tiền, KPI, giai đoạn) + kế hoạch 4 mảng Sản phẩm · Marketing · Kiếm tiền · Phản hồi |
| `update` | Hàng tuần / có review, lỗi, yêu cầu mới | `BACKLOG.md` đã chấm điểm → danh sách cho bản tiếp (🛑 người duyệt) → kế hoạch phát hành + việc marketing đi kèm |
| `new "<ý tưởng app>"` | Dựng app mới | Project Kotlin + Compose + M3, version catalog, kiến trúc UI/Domain/Data, Navigation, theme, CI build |
| `build` (mặc định) | Thêm màn hình/tính năng vào app có sẵn | Code + preview + test theo stack đang dùng |
| `ui` | Chọn hướng thiết kế, hoặc kiểm tra tuân thủ Material 3 | 2–3 hướng thiết kế, hoặc bảng audit M3 10 hạng mục + danh sách sửa |
| `review` | Muốn biết app đang tốt/xấu chỗ nào, nên thêm gì | `review/<ngày>/REPORT.md`: điểm /40, phát hiện có ảnh, gợi ý tính năng, so đối thủ, kế hoạch ưu tiên |
| `polish "<màn>"` | Làm một/vài màn đẹp hơn | Theme chỉnh ở gốc + màn đã sửa + ảnh trước/sau (light, dark, chữ to, tablet) |
| `ads` | Gắn hoặc sửa quảng cáo | Bản đồ vị trí ads (đã duyệt) → tích hợp GMA SDK + UMP consent + frequency cap |
| `perf` | Lag, ANR, mở app chậm, APK nặng | Số đo trước/sau (Macrobenchmark, Baseline Profile, Perfetto, R8) |
| `test` | Viết/sửa test | Unit test ViewModel, Compose UI test, screenshot test |
| `release` | Chuẩn bị lên Google Play | Checklist AAB, ký, targetSdk, Data safety, chính sách quảng cáo, store listing |

## Quy tắc vận hành bắt buộc

1. **Theo stack đang dùng.** Không chuyển XML → Compose, không đổi DI (Hilt/Koin), không thêm thư viện khi chưa hỏi. App mới mặc định: Kotlin, Compose + Material 3, version catalog, Hilt hoặc Koin, Navigation (Navigation 3 nếu dự án mới), Coroutines/Flow, Room/DataStore.
2. **Đặt tên theo coding style của team** — bắt buộc đọc `references/coding-style.md` trước khi viết hoặc review code Kotlin/XML (biến camelCase tiếng Anh đúng trật tự, boolean `is…`, `{Name}Activity/Fragment/Adapter/Entity`, `{name}Repository`, `On…Listener` + `on…`, layout `activity_/fragment_/item_…` khớp tên class). Code mới theo quy ước; không đổi tên hàng loạt code cũ khi chưa được duyệt. Bước 6 (Audit) chạy thêm checklist §7 của file đó.
3. **Kiến trúc chuẩn Android:** UI (Composable không giữ logic) → ViewModel (`StateFlow<UiState>`, một nguồn sự thật) → Repository. Thu thập state bằng `collectAsStateWithLifecycle()`. Không gọi mạng/DB trên main thread.
4. **UI/UX theo Material 3** — bắt buộc đọc `references/android-ux-m3.md` khi ở chế độ `new`, `build` có giao diện, `ui`, `ads`, `review`, `polish`. Với `review` và `polish` đọc thêm `references/ui-review.md` và làm đúng quy trình trong đó: review dựa trên ảnh chụp thật (không đoán), mỗi phát hiện có bằng chứng, dừng chờ người dùng chọn mục làm; `polish` luôn có ảnh trước/sau và không đổi luồng/hành vi. Màu/chữ/bo góc lấy từ `MaterialTheme`, không hardcode; touch target ≥ 48dp; edge-to-edge (bắt buộc từ targetSdk 35); điều hướng đổi theo độ rộng màn (bottom bar / rail / drawer).
5. **Quảng cáo phục vụ trải nghiệm, không phá trải nghiệm** — bắt buộc đọc `references/ads-placement.md` trước khi đề xuất hay code bất kỳ quảng cáo nào. Không bao giờ: interstitial lúc mở app/thoát app/giữa thao tác, ads trên lock screen, ads giả giao diện app, ads đè lên nút bấm, tự bấm hoặc khuyến khích bấm quảng cáo.
6. **Luôn dùng TEST ad unit ID và test device khi dev.** Chỉ thay bằng ad unit thật khi người dùng tự đưa ID và duyệt. Không bao giờ bấm vào quảng cáo thật để thử.
7. **Không báo "xong" khi chưa build và chạy được.** Tối thiểu `./gradlew assembleDebug lint testDebugUnitTest` qua; có giao diện thì xem trên emulator ở ≥ 2 kích thước. Không chạy được emulator → nói rõ phần nào chưa kiểm chứng.
8. **Việc chỉ người dùng làm được** (tạo tài khoản AdMob/Play Console, nhập thông tin thanh toán, ký app bằng keystore thật, bấm phát hành) — ghi vào handoff, không tự làm.
9. **Mọi app có APP-PLAN.md.** `roadmap` và `update` bắt buộc đọc `references/app-lifecycle.md`. Trước khi thêm tính năng, chạy quảng cáo kéo người dùng hay tăng tần suất ads: nói rõ giúp KPI nào và chỉ số bảo vệ nào (retention, rating, crash/ANR) có thể bị ảnh hưởng. Chính sách Google và crash luôn ưu tiên trước tính năng. Không chạy quảng cáo kéo người dùng khi retention chưa đạt mục tiêu.
10. `perf`: đo trước, sửa, đo lại — báo số liệu trước/sau. `release`: chạy lại checklist chính sách ads ở bước 6.

## Dùng skill chuyên sâu bên ngoài (nếu đã cài)

Skill này là "bộ điều phối" theo quy trình Vubuild. Khi cần chi tiết API cụ thể, ưu tiên skill chính thức nếu có trong danh sách skill của phiên — xem `references/external-skills.md` (repo, nội dung, lệnh cài). Ví dụ:

| Việc | Skill ngoài nên dùng |
|---|---|
| Cài GMA SDK, banner, interstitial, rewarded, kiểm tra tích hợp | `google-mobile-ads-*` (google/skills) |
| Edge-to-edge, layout màn lớn, Navigation 3, AGP 9, ANR, R8, chính sách Play | android/skills |
| Compose state/effects, animation, hiệu năng, test UI | chrisbanes/skills |
| Audit M3, kiến trúc, data layer, Gradle | rcosteira79/android-skills |
| Chụp màn emulator, render Compose preview | `android-cli` (android/skills) |
| Gợi ý phong cách, bảng màu, font, luật Compose/UX | `ui-ux-pro-max` — cách chuyển kết quả web sang M3 ở `references/ui-review.md` mục G |

Skill ngoài lo "viết code thế nào"; skill này giữ quy trình, cổng duyệt và luật đặt quảng cáo.

## Liên kết với skill khác

- Thông báo bản cập nhật lên fanpage/YouTube → `/vuship-design`, `/vuship-fanpage`, `/vuship-youtube`
- Thiết kế logo, icon app, ảnh store listing → `/vu-media`
- Mô tả CH Play, ASO, ảnh chụp màn hình có caption → `/vu-content`
- Chạy quảng cáo **để kéo người dùng về app** (UAC, Meta) → `/vu-campaign ads` (khác với ads *trong* app ở đây)
- Đo doanh thu ads / retention, A/B test tần suất → `/vu-cro-analytics`
- App React Native/Flutter → `/vu-frontend mobile` (vẫn dùng `references/ads-placement.md` của skill này cho phần ads)

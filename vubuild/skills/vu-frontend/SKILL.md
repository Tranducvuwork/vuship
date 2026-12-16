---
name: vu-frontend
description: Thiết kế và xây giao diện web/mobile (design: hướng thiết kế độc đáo + design tokens; build: React/Next/TanStack/Vue theo stack hiện có; style: CSS/Tailwind, accessible; ux: review UX và trải nghiệm AI; perf: tối ưu hiệu năng React; mobile: React Native/Flutter/Swift; page: dựng landing/page nhanh; webmcp: mở tính năng trang thành tool cho AI trong trình duyệt). Luôn kiểm tra bằng trình duyệt trước khi báo xong.
---

# Vubuild Frontend — Thiết kế & Xây giao diện

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Đọc ngữ cảnh]          -> Stack, component sẵn có, design tokens, brand, màn hình tương tự trong repo
            │
            ▼
[2. Hướng thiết kế (AI)]   -> 2–3 hướng: bố cục, typography, màu, chuyển động (mode design / page)
            │                  🛑 DỪNG CHỜ NGƯỜI CHỌN hướng (bỏ qua nếu đã có design/mockup)
            ▼
[3. Tokens & Component]    -> Tái dùng component/tokens có sẵn; chỉ tạo mới khi thiếu
            │
            ▼
[4. Xây (AI)]              -> Code theo stack hiện có; responsive; trạng thái loading/empty/error/disabled
            │
            ▼
[5. Kiểm tra trình duyệt]  -> Mở trang: desktop + mobile, bàn phím, tương phản, console lỗi, ảnh chụp
            │
            ▼
[6. Handoff]               -> Ảnh chụp, file thay đổi, checklist a11y → /vu-review
```

## Các chế độ

| Chế độ | Dùng khi |
|---|---|
| `design` | Cần hướng thiết kế mới, design system, tokens (màu, font, spacing, radius) |
| `build` (mặc định) | Xây màn hình/component theo yêu cầu hoặc mockup |
| `style` | Sửa giao diện, Tailwind/CSS, dark mode, accessible (WCAG AA) |
| `ux` | Review UX: luồng, nhãn, lỗi, trải nghiệm tính năng AI (chờ, hủy, sửa kết quả) |
| `perf` | React chậm: re-render, bundle lớn, waterfall dữ liệu, ảnh chưa tối ưu |
| `mobile` | Tính năng app di động (React Native, Flutter, SwiftUI). App Android native Kotlin/Compose hoặc gắn quảng cáo trong app → dùng `/vu-android` |
| `page` | Landing page / trang marketing dựng nhanh, có copy và CTA |
| `webmcp` | Mở hành động của trang thành tool có schema để agent trong trình duyệt gọi được |

## Quy tắc vận hành bắt buộc

1. **Theo stack đang dùng.** Không đổi framework, không thêm thư viện UI mới khi chưa hỏi.
2. **Không giao diện "AI mặc định":** tránh gradient tím chung chung, emoji làm icon, card lồng card. Có chủ đích về typography và khoảng trắng.
3. **Accessible là bắt buộc:** nhãn cho input, focus nhìn thấy được, tương phản ≥ 4.5:1, điều khiển được bằng bàn phím.
4. **Không báo "xong" khi chưa xem trong trình duyệt** ở ít nhất 2 kích thước màn hình. Không mở được → nói rõ chưa kiểm chứng giao diện.
5. `perf`: đo trước (Lighthouse/profiler/bundle size), sửa, đo lại — báo số liệu trước/sau.

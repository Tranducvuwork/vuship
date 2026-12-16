# Repo skill Android & quảng cáo bên ngoài (đã khảo sát 2026-12-16)

Số sao và nội dung tại thời điểm khảo sát. Đọc README/LICENSE trước khi cài; skill bên ngoài là code của người khác.

## Đã cài trên máy này (2026-12-16)

`android/skills` (44 skill), `google/skills` phần `google-mobile-ads-*` (6 skill) và `ui-ux-pro-max` (1 skill) đã được tải vào `~/.claude/vendor-skills/` và symlink vào `~/.claude/skills/`. Cập nhật / cài lại trên máy khác:

```bash
bash <thư mục vubuild>/scripts/sync-google-skills.sh   # trong Vuship: bash vubuild/scripts/sync-google-skills.sh
```

Lưu ý: skill `android-cli` có hướng dẫn cài Android CLI bằng `curl … | bash` từ dl.google.com — chỉ chạy khi người dùng đồng ý.

## Nên dùng (chính thức / uy tín)

| Repo | Sao · License | Có gì đáng dùng | Cài cho Claude Code |
|---|---|---|---|
| [android/skills](https://github.com/android/skills) — Google Android team | ~11k · Apache-2.0 | `edge-to-edge`, `adaptive` (màn lớn), `navigation-3`, `jetpack-compose-performance`, `migrate-xml-views-to-jetpack-compose`, `anr-audit-and-fix`, `r8-analyzer`, `play-policy-insights`, `play-billing-library-version-upgrade`, `agp-9-upgrade`, `testing-setup`, `android-permissions-security`, `camerax` | `/plugin marketplace add android/skills` rồi `/plugin install android-skills@android-skills` — hoặc `android skills add <tên>` bằng Android CLI |
| [google/skills](https://github.com/google/skills) — thư mục `skills/ads/` | ~26k · Apache-2.0 | `google-mobile-ads-get-started`, `-banner`, `-interstitial`, `-rewarded`, `-validate`, `-android-migrate-to-next-gen` (GMA Next-Gen SDK) | Sao chép từng thư mục skill vào `~/.claude/skills/` |
| [chrisbanes/skills](https://github.com/chrisbanes/skills) | ~1.2k · Apache-2.0 | `compose-state-and-effects`, `compose-animations`, `compose-component-design`, `compose-performance`, `compose-ui-testing-patterns`, `kotlin-concurrency-and-flow`, `kotlin-api-design`, `gradle-run` | Theo README (plugin marketplace) |
| [rcosteira79/android-skills](https://github.com/rcosteira79/android-skills) | ~190 · MIT | `android-ux` (audit M3 10 hạng mục), `compose`, `android-data-layer`, `android-testing`, `modularization`, `gradle-build-performance`, `kotlin-flows` | Plugin Claude Code theo README |

## Tham khảo thêm

| Repo | Ghi chú |
|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (~164k, MIT) | Kho "trí tuệ thiết kế": 80 phong cách UI, bảng màu, font, motion, có dữ liệu stack `jetpack-compose` và `app-interface`. Thiên về web nhưng dùng tốt để chọn hướng thiết kế/bảng màu. Có script Python/Node — rà trước khi cài |
| [new-silvermoon/awesome-android-agent-skills](https://github.com/new-silvermoon/awesome-android-agent-skills) (~1k, Apache-2.0) | Bộ skill kiến trúc, ViewModel, accessibility, emulator, XML→Compose |
| [aldefy/compose-skill](https://github.com/aldefy/compose-skill) (~600) | `compose-expert`, dẫn chứng từ source androidx. **License không rõ** — chỉ đọc tham khảo |
| [dpconde/claude-android-skill](https://github.com/dpconde/claude-android-skill), [Drjacky/claude-android-ninja](https://github.com/Drjacky/claude-android-ninja) | Một SKILL.md về kiến trúc + Navigation3 + Gradle |
| [zakariaf/ReactNative-Skills](https://github.com/zakariaf/ReactNative-Skills) | `admob-ads-and-consent` cho React Native |
| [composables.com/skills](https://composables.com/skills) | Danh mục ~300 skill Android/Compose/KMP |

## Cách phối hợp với vu-android

- vu-android giữ **quy trình + cổng duyệt + luật đặt ads**; skill ngoài cung cấp **chi tiết API mới nhất**.
- Nếu skill ngoài mâu thuẫn với `ads-placement.md` về chính sách → kiểm tra trang chính sách Google gốc, cập nhật file này.
- Khảo sát lại mỗi 3–6 tháng: android/skills và google/skills cập nhật liên tục.

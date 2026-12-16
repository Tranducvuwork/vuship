# Review UI/UX app Android & làm đẹp

Dùng cho chế độ `review` (chấm điểm + gợi ý nên thêm gì) và `polish` (làm đẹp màn hình cụ thể).
Đi kèm `android-ux-m3.md` (luật nền tảng) — file này nói về **chất lượng cảm nhận**: app trông có "xịn" không, dùng có sướng không, còn thiếu gì.

---

## A. Quy trình review (chế độ `review`)

```
[1. Thu thập]      -> Ảnh chụp mọi màn chính (light + dark), quay luồng chính, đọc code UI/theme
[2. Bối cảnh]      -> App làm gì, cho ai, 3 việc chính người dùng làm; 3 đối thủ trên CH Play
[3. Chấm điểm]     -> 8 khía cạnh (mục B), mỗi khía cạnh 1–5 điểm + bằng chứng (ảnh/file:dòng)
[4. Phát hiện]     -> Mỗi vấn đề: màn nào, vấn đề, vì sao ảnh hưởng, cách sửa, mức độ, công sức
[5. Nên thêm gì]   -> Gợi ý tính năng/trải nghiệm theo loại app (mục D) — đánh dấu cái nào đối thủ đã có
[6. Ưu tiên]       -> Ma trận tác động × công sức → "Làm ngay" / "Đợt sau" / "Cân nhắc"
                      🛑 DỪNG CHỜ NGƯỜI CHỌN mục nào làm → chuyển sang `polish` / `build`
```

### Bước 1 — Thu thập bằng chứng (không review bằng trí tưởng tượng)

Có emulator/thiết bị:

```bash
./gradlew installDebug
adb shell am start -n <package>/<MainActivity>
adb exec-out screencap -p > review/01-home-light.png
adb shell cmd uimode night yes   # chụp lại bản dark, xong thì: night no
adb shell settings put system font_scale 1.5   # kiểm tra chữ to, xong đặt lại 1.0
adb shell screenrecord /sdcard/flow.mp4         # quay luồng chính (Ctrl+C để dừng), rồi adb pull
```

Hoặc dùng skill `android-cli` (render Compose preview, chụp màn hình emulator) nếu có Android CLI.
Không chạy được app → xin người dùng gửi ảnh chụp màn hình, hoặc đọc `@Preview` và theme trong code; ghi rõ "review từ code, chưa xem trên máy".

Lưu tất cả vào `review/<ngày>/` trong repo app, đặt tên `NN-tên-màn-trạng-thái.png`.

### Bước 2 — Đối thủ

Tìm 3 app cùng loại có rating cao trên CH Play. Ghi lại: bố cục màn chính, luồng tạo/thực hiện việc chính, cách họ kiếm tiền (ads/premium), và **5 đánh giá 1–2 sao gần nhất** (người dùng ghét gì → cơ hội cho mình). Chỉ đọc trang công khai, không tải APK.

---

## B. 8 khía cạnh chấm điểm (1–5)

| # | Khía cạnh | 5 điểm trông như thế nào | Câu hỏi kiểm tra |
|---|---|---|---|
| 1 | **Ấn tượng đầu tiên** | 5 giây đầu hiểu app làm gì, thấy giá trị trước khi bị đòi đăng ký/quyền | Màn đầu có nói rõ "app này giúp gì"? Bao nhiêu chạm tới giá trị đầu tiên? |
| 2 | **Thứ bậc thị giác** | Mỗi màn có 1 điểm nhấn chính, mắt biết nhìn đâu trước | Nheo mắt nhìn ảnh chụp: còn thấy nút chính không? Có > 1 nút "primary"? |
| 3 | **Nhất quán & hệ thống** | Màu, chữ, bo góc, khoảng cách, icon cùng một hệ | Có bao nhiêu cỡ chữ/bo góc/màu khác nhau trong code? (lệnh rg trong `android-ux-m3.md`) |
| 4 | **Luồng chính** | Việc chính làm được ít chạm, không ngõ cụt, Back đúng | Đếm số chạm cho 3 việc chính; có màn nào không có lối ra? |
| 5 | **Phản hồi & trạng thái** | Mọi thao tác có phản hồi; loading/empty/error/offline đều được thiết kế | Bấm nút có ripple/haptic? Màn trống có hướng dẫn? Mất mạng thì sao? |
| 6 | **Chuyển động & cảm giác** | Chuyển màn mượt, có ý nghĩa, không giật; 60fps | Có hoạt ảnh nào thừa/thiếu? Cuộn danh sách có giật? |
| 7 | **Tiếp cận & thích ứng** | Dark mode, chữ to 200%, TalkBack, tablet/xoay đều ổn | Xem lại ảnh dark + font 1.5x + tablet |
| 8 | **Quảng cáo & kiếm tiền** | Ads không chen vào việc chính, premium được giới thiệu tử tế | Áp checklist `ads-placement.md` §7 |

Tổng / 40. Dưới 24: cần làm lại nền tảng (theme, điều hướng). 24–32: polish. Trên 32: tinh chỉnh chi tiết và thêm tính năng tạo "khoảnh khắc thích thú".

### Mức độ phát hiện

- **Nghiêm trọng** — chặn việc chính, mất dữ liệu, vi phạm chính sách, không dùng được với TalkBack.
- **Cao** — gây bối rối/sai thao tác thường xuyên, trông thiếu chuyên nghiệp ngay ở màn chính.
- **Trung bình** — thiếu nhất quán, trạng thái chưa thiết kế, chuyển động thô.
- **Thấp** — tinh chỉnh thẩm mỹ.

---

## C. Làm đẹp (chế độ `polish`) — 12 đòn bẩy, theo thứ tự hiệu quả

1. **Một màu nhấn duy nhất.** Màu thương hiệu chỉ cho hành động chính và trạng thái chọn; phần còn lại dùng surface/surfaceContainer trung tính. Đa số app "xấu" là do quá nhiều màu.
2. **Thang chữ rõ ràng.** Tối đa 4–5 cỡ chữ trên một màn; tiêu đề đậm và to hơn hẳn nội dung (tỉ lệ ≥ 1.25). Dùng `headlineSmall`/`titleMedium`/`bodyLarge`/`labelLarge`, không đặt cỡ lẻ.
3. **Khoảng trắng hào phóng.** Lề 16dp (điện thoại) – 24dp (tablet); khoảng cách giữa các nhóm (24–32dp) lớn hơn rõ rệt khoảng cách trong nhóm (8–12dp). Nhóm bằng khoảng trắng trước, đường kẻ/card sau.
4. **Bớt card, bớt viền.** Không card lồng card; danh sách dùng `ListItem` phẳng; card chỉ khi nội dung là một đơn vị có thể bấm.
5. **Icon cùng một bộ.** Material Symbols cùng kiểu (Outlined *hoặc* Rounded), cùng độ đậm; icon đang chọn dùng bản Filled. Không trộn emoji, không trộn bộ icon.
6. **Ảnh & minh hoạ.** Ảnh có tỉ lệ cố định, bo góc theo `shapes`, placeholder khi tải (Coil). Màn trống có minh hoạ đơn giản cùng phong cách + 1 câu + 1 nút.
7. **Chuyển động có chủ đích.** Shared element từ danh sách → chi tiết; `animateContentSize` khi mở rộng; `AnimatedContent` cho đổi số/trạng thái; dùng token thời lượng M3; tôn trọng "tắt hoạt ảnh".
8. **Phản hồi xúc giác.** `HapticFeedbackType` cho thao tác quan trọng (hoàn thành, xoá, kéo thả), không rung mọi nút.
9. **Màn chính có "anh hùng".** Một vùng nổi bật trả lời "hôm nay tôi nên làm gì" (số liệu chính, việc tiếp theo, nút hành động lớn) thay vì danh sách trơn.
10. **Trạng thái đầy đủ & đẹp.** Skeleton thay spinner; empty state thân thiện; lỗi nói tiếng người + nút thử lại; Snackbar có Undo.
11. **Dark mode thật sự.** Không đen tuyền `#000` cho nền (trừ app tiết kiệm pin OLED), surface có tông; ảnh/minh hoạ không chói trong dark.
12. **Chi tiết nhỏ tạo cảm giác cao cấp.** Icon app adaptive + themed icon (Android 13+); splash khớp thương hiệu; predictive back có hoạt ảnh; số dùng chữ số đều (tabular) trong bảng; định dạng ngày/tiền theo locale.

### Cách làm `polish` an toàn

1. Chốt/viết lại theme trước (`Color.kt`, `Type.kt`, `Shape.kt`, `Theme.kt`) — sửa ở gốc thì mọi màn đẹp lên cùng lúc.
2. Viết `@Preview` cho màn cần polish ở: light, dark, font 1.5x, tablet (`@PreviewScreenSizes`, `@PreviewFontScale`, `@PreviewLightDark`).
3. Chụp **trước** → sửa → chụp **sau**, đặt cạnh nhau trong báo cáo. Có thể thêm screenshot test (Roborazzi/Paparazzi hoặc Compose Preview Screenshot Testing) để khoá giao diện đã duyệt.
4. Mỗi lần polish chỉ 1–3 màn; không đổi hành vi/luồng trong lúc polish (đổi luồng là việc của `build`).

---

## D. "Nên thêm gì" — danh mục gợi ý theo loại app

Chỉ gợi ý cái **phục vụ 3 việc chính** của app; mỗi gợi ý ghi rõ lợi ích + công sức (S/M/L) + đối thủ nào đã có.

| Nhóm | Gợi ý | Hợp với |
|---|---|---|
| Giữ chân | Widget màn hình chính (Glance), thông báo nhắc thông minh (không spam), streak/tiến độ | Thói quen, học tập, ghi chép, tài chính |
| Nhanh hơn | Tìm kiếm toàn app, gần đây/yêu thích, App Shortcuts (nhấn giữ icon), Quick Settings tile | Mọi app có nhiều nội dung |
| Cá nhân hoá | Dynamic color theo hình nền, chọn chủ đề, cỡ chữ trong app, ngôn ngữ theo app (per-app language) | Mọi app |
| Chia sẻ & lan truyền | Chia sẻ kết quả thành ảnh đẹp (thẻ có thương hiệu), deep link, mời bạn | Tiện ích, game, học tập, sức khoẻ |
| Tin cậy | Sao lưu/khôi phục, đồng bộ nhiều thiết bị, xuất dữ liệu (CSV/PDF), khoá app bằng sinh trắc học | Ghi chép, tài chính, nhật ký |
| Onboarding | Dùng thử không cần tài khoản, mẫu dữ liệu có sẵn, gợi ý ngữ cảnh lần đầu (tooltip) thay vì slide dài | Mọi app |
| Màn lớn | List-detail 2 cột trên tablet/foldable, hỗ trợ bàn phím & chuột | App năng suất, đọc |
| AI trên máy | Tóm tắt, gợi ý, phân loại bằng Gemini Nano (skill `ml-kit-genai-*`) — chỉ khi thật sự giúp việc chính | Ghi chép, đọc, ảnh |
| Kiếm tiền tử tế | Gói "Gỡ quảng cáo", rewarded để mở tính năng, màn premium so sánh rõ Free vs Pro | App có ads |
| Hoàn thiện | Đánh giá trong app (In-App Review API) đúng lúc vui, cập nhật trong app (In-App Updates), màn "Có gì mới" | Mọi app |

---

## E. Mẫu báo cáo (lưu `review/<ngày>/REPORT.md` trong repo app)

```markdown
# Review UI/UX — <Tên app> — <ngày>
Phiên bản: <versionName> · Cách review: <trên máy / từ code> · Thiết bị: <...>

## Tóm tắt
Điểm: <x>/40 — <1 câu kết luận>. 3 việc nên làm ngay: ...

## Điểm theo khía cạnh
| Khía cạnh | Điểm | Bằng chứng chính |

## Phát hiện
| # | Màn | Vấn đề | Vì sao quan trọng | Cách sửa | Mức độ | Công sức | Ảnh |

## Nên thêm
| Gợi ý | Lợi ích | Công sức | Đối thủ đã có |

## So với đối thủ
| | App mình | Đối thủ A | B | C |

## Kế hoạch
Làm ngay (tác động cao, công sức thấp) / Đợt sau / Cân nhắc
```

## F. Nguồn tham khảo

- Material 3: https://m3.material.io · Android UI design: https://developer.android.com/design/ui
- 10 nguyên tắc usability của Nielsen: https://www.nngroup.com/articles/ten-usability-heuristics/
- Skill tham khảo: `ui-ux-pro-max` (đã cài — xem mục G), `android-ux` (rcosteira79/android-skills), `adaptive`, `edge-to-edge`, `android-cli` (android/skills — đã cài).

---

## G. Dùng `ui-ux-pro-max` cho app Android (đã cài)

Skill này có dữ liệu thiết kế chạy offline (Python stdlib). Gọi bằng đường dẫn tuyệt đối, chạy từ thư mục app:

```bash
UUPM=~/.claude/skills/ui-ux-pro-max/scripts/search.py
python3 "$UUPM" "<loại app> <ngành> <từ khoá>" --design-system -p "<Tên app>" --format markdown  # gợi ý phong cách + màu + font
python3 "$UUPM" "<chủ đề>" --stack jetpack-compose            # luật Compose (navigation, state, list…)
python3 "$UUPM" "<chủ đề>" --domain ux                        # luật UX chung
python3 "$UUPM" "<ngành>" --domain color                      # bảng màu theo ngành
python3 "$UUPM" "<cảm giác>" --domain typography              # cặp font
```

Kết quả `--design-system` thiên về web — **chuyển đổi trước khi dùng**:
- Bỏ phần "Pattern / Sections / CTA" (của landing page).
- Màu: lấy Primary làm **seed color** → sinh color scheme M3 (Material Theme Builder) thay vì dán thẳng hex; map Background/Card/Muted/Destructive → `surface`/`surfaceContainer*`/`onSurfaceVariant`/`error`.
- Font: tải qua Google Fonts (downloadable fonts) hoặc đóng gói `res/font`, gán vào `Typography` M3.
- Phong cách nặng hiệu ứng (glassmorphism, blur lớn, gradient động) → giảm mức độ: `Modifier.blur` chỉ chạy Android 12+ và tốn GPU; ưu tiên tông surface + elevation tonal.
- Luôn kiểm tra lại tương phản 4.5:1 và dark mode sau khi chuyển.

Dùng ở bước 2 (Hướng UI/UX) của `new`/`ui` để có 2–3 hướng có cơ sở, và ở `polish` khi cần đổi bảng màu/font.

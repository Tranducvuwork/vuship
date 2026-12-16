# UI/UX Android theo Material 3

Tóm tắt có chủ đích cho app Kotlin + Compose. Chi tiết API: skill `adaptive`, `edge-to-edge`, `navigation-3` (android/skills), `compose-*` (chrisbanes/skills), `android-ux` (rcosteira79/android-skills).
Tài liệu gốc: https://m3.material.io , https://developer.android.com/design/ui , https://developer.android.com/develop/ui/compose/designsystems/material3

## 1. Hướng thiết kế (bước 2)

Đưa người dùng chọn 2–3 hướng, mỗi hướng gồm:
- **Màu**: seed color thương hiệu → sinh color scheme M3 (Material Theme Builder); dynamic color Android 12+ bật hay tắt (tắt nếu thương hiệu mạnh).
- **Chữ**: 1 font hiển thị (display/headline) + 1 font nội dung; dùng type scale M3, không đặt `fontSize` lẻ.
- **Hình khối**: mức bo góc (mềm 16–28dp hay vuông 4–8dp) dùng thống nhất.
- **Chuyển động**: mức độ (tối giản / biểu cảm M3 Expressive).
- **Bố cục chính** cho compact và expanded (điện thoại / tablet).

Tránh "giao diện AI mặc định": tím gradient chung chung, emoji làm icon, card lồng card, mọi thứ đều đổ bóng.

## 2. Luật nền tảng (không thương lượng)

| Hạng mục | Luật |
|---|---|
| Edge-to-edge | Bắt buộc từ targetSdk 35. `enableEdgeToEdge()`; xử lý `WindowInsets` (status bar, navigation bar, IME, display cutout); dùng `Scaffold` để insets tự truyền. Banner quảng cáo cũng phải nằm trong vùng an toàn |
| Touch target | ≥ 48×48dp, khoảng cách giữa 2 vùng bấm ≥ 8dp |
| Lưới | Khoảng cách bội số 4dp/8dp; lề màn điện thoại 16dp |
| Màu | Lấy từ `MaterialTheme.colorScheme` (primary, surface, surfaceContainer*, on*…), không hex cứng; dark theme đầy đủ |
| Chữ | `MaterialTheme.typography`; hỗ trợ font scale đến 200% không vỡ layout (không cố định chiều cao chứa chữ) |
| Tương phản | Chữ thường ≥ 4.5:1; chữ lớn và thành phần UI ≥ 3:1 |
| Elevation | Phân tầng bằng tông màu surface container, đổ bóng chỉ cho dialog/menu/FAB |
| Component | Chỉ `androidx.compose.material3`, không trộn Material 2 |
| Back | Hỗ trợ predictive back; Back luôn đưa về màn trước, không bao giờ kích hoạt quảng cáo |

## 3. Điều hướng & màn lớn

| Window width class | Điều hướng | Bố cục |
|---|---|---|
| Compact (< 600dp, điện thoại) | Navigation bar dưới (3–5 mục) | 1 cột |
| Medium (600–840dp, foldable mở, tablet dọc) | Navigation rail | List-detail 1 hoặc 2 pane |
| Expanded (≥ 840dp, tablet ngang) | Rail hoặc drawer cố định | List-detail 2 pane, nội dung đọc giới hạn ~840dp và căn giữa |

Dùng `NavigationSuiteScaffold` + `ListDetailPaneScaffold` (material3-adaptive) thay vì tự `if/else`. Mỗi mục điều hướng có **icon + nhãn**. Không đặt nội dung tương tác ngang bản lề foldable. Không khoá xoay màn hình trừ khi bắt buộc (game, camera).

## 4. Trạng thái màn hình

Mỗi màn có đủ: **loading** (skeleton/progress, không spinner toàn màn > 1s nếu có thể hiện dữ liệu cũ), **empty** (giải thích + hành động tiếp theo), **error** (nói rõ chuyện gì, nút thử lại), **offline**, **thành công** (Snackbar, không Toast cho thông tin quan trọng). Hành động phá huỷ cần xác nhận hoặc Undo.

## 5. Luồng quan trọng

- **Onboarding** ngắn (≤ 3 màn), cho bỏ qua; xin quyền **đúng lúc cần**, kèm giải thích trước hộp thoại hệ thống; xử lý cả khi bị từ chối.
- **Splash**: dùng SplashScreen API, không màn splash tự chế giữ người dùng chờ. App open ad (nếu có) phủ lên giai đoạn loading này.
- **Form**: nhãn rõ, bàn phím đúng loại (`KeyboardOptions`), báo lỗi ngay dưới ô, IME action "Tiếp" / "Xong".
- **Thông báo**: xin `POST_NOTIFICATIONS` (Android 13+) sau khi người dùng thấy giá trị, không ngay lần mở đầu.

## 6. Accessibility (TalkBack)

`contentDescription` cho icon/ảnh có nghĩa (`null` cho trang trí); gộp item phức hợp bằng `Modifier.semantics(mergeDescendants = true)`; tiêu đề mục `semantics { heading() }`; thứ tự đọc hợp lý; không truyền thông tin chỉ bằng màu.

## 7. Audit M3 (chế độ `ui`) — chấm Pass / Partial / Fail

1. Màu từ color scheme, dark theme đúng
2. Typography từ type scale
3. Shape thống nhất từ `MaterialTheme.shapes`
4. Elevation bằng tông surface
5. Chỉ component M3, dùng đúng vai trò
6. Lưới 8dp, responsive theo window size class, giới hạn bề rộng nội dung
7. Điều hướng đúng theo bề rộng, có nhãn, có trạng thái chọn
8. Chuyển động dùng token thời lượng/easing, tôn trọng "tắt hoạt ảnh"
9. Accessibility: tương phản, 48dp, TalkBack, font scale 200%
10. Edge-to-edge & insets, predictive back

Lệnh tìm nhanh vi phạm:

```bash
rg 'Color\(0x[0-9a-fA-F]{6,8}\)' --glob '*.kt' -l          # màu hardcode
rg 'RoundedCornerShape\(\s*\d+(\.\d+)?\.dp' --glob '*.kt' -l  # bo góc hardcode
rg 'import androidx\.compose\.material\.' --glob '*.kt' -l   # còn Material 2
rg 'fontSize\s*=' --glob '*.kt' -l                            # cỡ chữ lẻ
```

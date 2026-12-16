# Coding style Android — quy ước đặt tên

Quy ước của team. **Bắt buộc** cho mọi code Android mới (chế độ `new`, `build`, `ads`, `polish`, `test`) và là một mục kiểm tra khi review.
Với dự án có sẵn đang theo quy ước khác: code mới theo file này, **không** đổi tên hàng loạt code cũ khi chưa được người dùng duyệt (đổi tên là một việc riêng, có test đi kèm).

Nguyên tắc chung cho mọi tên: **tiếng Anh, có nghĩa, gợi nhớ, đúng trật tự từ tiếng Anh** (tính từ/bổ ngữ đứng trước danh từ chính).

| Nên | Không nên |
|---|---|
| `adManager`, `screenName`, `eventTracker` | `nameScreen`, `trackerEvent` |

---

## 1. Biến

| Loại | Format | Ví dụ |
|---|---|---|
| Biến thường | camelCase | `adManager`, `screenName`, `eventTracker` |
| View component (cách 1 — đầy đủ) | `{name}{Component}` | `todoRecyclerView`, `nameTextView` |
| View component (cách 2 — viết tắt) | `{viếtTắtComponent}{Name}` | `ivBack`, `llContainer`, `tvContent`, `etCategory`, `rvTodo` |
| Repository | `{name}Repository` | `todoRepository`, `categoryRepository` |
| Đối tượng custom class | Tên class, chữ đầu viết thường | `Category` → `category`, `AssistantInput` → `assistantInput` |
| Đối tượng custom class (rút gọn) | Được rút gọn khi tên class quá dài **và** ngữ cảnh vẫn rõ nghĩa | `AssistantInput` → `input` (trong hàm chỉ xử lý input của assistant) |
| Boolean | `is{Name}{Action}` | `isButtonEnabled`, `isCategorySelected` |

**Mỗi dự án chọn một cách** đặt tên view (đầy đủ *hoặc* viết tắt) và dùng thống nhất; xem dự án đang dùng cách nào trước khi viết.

Bảng viết tắt component (cách 2):

| Component | Viết tắt | Component | Viết tắt |
|---|---|---|---|
| TextView | `tv` | RecyclerView | `rv` |
| EditText / TextInputEditText | `et` | LinearLayout | `ll` |
| ImageView | `iv` | ConstraintLayout | `cl` |
| Button / MaterialButton | `btn` | FrameLayout | `fl` |
| ImageButton | `ib` | CardView / MaterialCardView | `cv` |
| CheckBox | `cb` | Switch / SwitchMaterial | `sw` |
| RadioButton | `rb` | ProgressBar | `pb` |
| ViewPager2 | `vp` | TabLayout | `tl` |
| Toolbar | `toolbar` | NestedScrollView | `nsv` |

## 2. Class

| Loại | Format | Ví dụ |
|---|---|---|
| Activity | `{Name}Activity` | `MainActivity`, `DetailActivity` |
| Fragment | `{Name}Fragment` | `TodoFragment`, `CalendarFragment` |
| Adapter | `{Name}Adapter` | `MessageAdapter`, `TodoAdapter` |
| Model database | `{Name}Entity` | `TodoEntity`, `CategoryEntity` |

## 3. Interface (listener)

| Trường hợp | Format | Ví dụ |
|---|---|---|
| Nằm trong custom view | `On{TênCustomView}Listener` | `MessageTextView` có interface bên trong → `OnMessageTextViewListener` |
| Độc lập | `On{Action}Listener` | `OnItemClickListener`, `OnDataChangeListener` |
| Function trong interface | `on{Action}` | `onClick`, `onVolumeChanged` |

## 4. Function

camelCase, tiếng Anh có nghĩa, thường là **động từ + đối tượng**: `getCountry`, `createMessage`, `loadInterstitialAd`, `showConsentForm`.

## 5. Layout XML

Chữ thường, cách nhau bằng dấu gạch dưới; tên **phải khớp** tên class.

| Loại | Format | Class → layout |
|---|---|---|
| Activity | `activity_{name}` | `MainActivity` → `activity_main`, `CategoryActivity` → `activity_category` |
| Fragment | `fragment_{name}` | `TodoFragment` → `fragment_todo` |
| DialogFragment | `fragment_{name}_dialog` | `CategoryDialogFragment` → `fragment_category_dialog`, `LoadingDialogFragment` → `fragment_loading_dialog` |
| BottomSheetDialogFragment | `fragment_{name}_bottom_sheet` | `CategoryBottomSheet` → `fragment_category_bottom_sheet` |
| Item của adapter | `item_{name}_layout` | `MessageAdapter` → `item_message_layout`, `TodoAdapter` → `item_todo_layout` |
| Custom view | `item_{name}_view` | `MessageView` → `item_message_view`, `TodoView` → `item_todo_view` |

---

## 6. Áp dụng cho Jetpack Compose (bổ sung, cùng tinh thần quy ước trên)

Quy ước gốc viết cho View/XML. Khi app dùng Compose, áp dụng như sau:

| Loại | Format | Ví dụ |
|---|---|---|
| Màn hình (Composable cấp màn) | `{Name}Screen` | `TodoScreen`, `CategoryScreen` |
| ViewModel | `{Name}ViewModel` | `TodoViewModel` |
| UI state | `{Name}UiState` | `TodoUiState` |
| Composable component | Danh từ PascalCase, không tiền tố | `TodoItem`, `CategoryChip`, `AdBanner` |
| Dialog / Bottom sheet Composable | `{Name}Dialog`, `{Name}BottomSheet` | `CategoryDialog`, `CategoryBottomSheet` |
| Callback tham số | `on{Action}` (giống function trong interface) | `onItemClick`, `onCategorySelected` |
| DAO (Room) | `{Name}Dao` | `TodoDao` |
| Boolean state | `is{Name}{Action}` | `isLoading`, `isAdLoaded`, `isCategorySelected` |

## 7. Checklist khi review

1. Tên tiếng Anh, có nghĩa, không ngược trật tự (`nameScreen` ✗ → `screenName` ✓).
2. Biến camelCase; boolean bắt đầu bằng `is`.
3. View component cùng một cách (đầy đủ hoặc viết tắt) trong toàn dự án.
4. Activity/Fragment/Adapter/Entity/Repository đúng hậu tố.
5. Listener `On…Listener`, hàm trong listener `on…`.
6. Layout XML đúng tiền tố/hậu tố và khớp tên class.
7. Function là động từ.

Lệnh tìm nhanh vi phạm phổ biến:

```bash
rg -n 'val (name|tracker|data)[A-Z]\w* *=' --glob '*.kt'                    # nghi ngờ đặt tên ngược (soát tay)
rg -n '(val|var) +(enabled|selected|loading|visible)\w*\s*[:=]\s*(true|false|Boolean)' --glob '*.kt'  # boolean thiếu tiền tố is
find app/src/main/res/layout* -name '*.xml' | rg -v '/(activity|fragment|item)_[a-z0-9_]+\.xml$'          # layout sai tiền tố
```

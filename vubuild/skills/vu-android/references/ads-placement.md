# Đặt quảng cáo hợp lý trong app Android

Mục tiêu: doanh thu bền mà **không làm người dùng gỡ app, không bị AdMob tắt quảng cáo, không bị Play gỡ app**.
Phân biệt rõ 2 loại quy tắc:

- **[Chính sách]** — vi phạm là bị cảnh báo, hạn chế phân phát, khoá tài khoản AdMob hoặc gỡ app. Không bao giờ vượt.
- **[Khuyến nghị]** — kinh nghiệm/hướng dẫn tối ưu; điều chỉnh bằng A/B test.

Nguồn gốc (đọc lại khi nghi ngờ, chính sách thay đổi theo thời gian):
- AdMob — Interstitial guidance: https://support.google.com/admob/answer/6201362
- AdMob — Ad placement policies / native: https://support.google.com/admob/answer/6329638 , https://support.google.com/admob/answer/6240814
- AdMob — Rewarded policy: https://support.google.com/admob/answer/7313578
- AdMob — App open ads: https://support.google.com/admob/answer/9341964
- AdMob — EU consent (CMP/TCF): https://support.google.com/admob/answer/10448803
- Google Play — Ads policy (disruptive/unexpected ads): https://support.google.com/googleplay/android-developer/answer/9857753

---

## 1. Chọn định dạng

| Định dạng | Hợp với | Cách dùng đúng |
|---|---|---|
| **Banner thích ứng neo (anchored adaptive)** | Hầu hết app, màn hình dùng lâu | Neo dưới cùng, **trên** thanh điều hướng/bottom bar không đè lên nó; mặc định dùng *large anchored adaptive* |
| **Banner inline adaptive** | Feed, bài viết dài | Chèn giữa nội dung, cách xa nút bấm |
| **Native** | Feed/danh sách, app đọc tin, mạng xã hội | Trông hợp với UI nhưng **luôn có nhãn "Quảng cáo"/"Ad"** và AdChoices |
| **Interstitial** | Chuyển cảnh tự nhiên: xong 1 việc, hết màn chơi | Ít, đúng lúc, có cooldown |
| **Rewarded** | Đổi lấy lợi ích: thêm lượt, mở khoá, xem kết quả cao cấp | Người dùng **chủ động bấm** để xem |
| **Rewarded interstitial** | Thưởng tại điểm chuyển cảnh | Bắt buộc màn giới thiệu có nút "Không, cảm ơn" và thời gian để từ chối |
| **App open** | App mở nhiều lần/ngày (≥ 1 lần/4 giờ cho hiệu quả tốt) | Trên splash/loading lúc mở hoặc quay lại từ nền; không dùng cho app thuộc chương trình Gia đình |

**Mặc định đề xuất cho app mới:** banner neo ở màn dùng nhiều + rewarded cho tính năng premium + (tuỳ) 1 interstitial ở điểm "xong việc". Thêm app open / native chỉ khi số liệu cho thấy cần.

## 2. Không bao giờ làm [Chính sách]

- Interstitial **khi mở app**, **khi thoát app**, hoặc bị kích hoạt bởi nút Home/Back để thoát.
- Interstitial **bất ngờ** — giữa lúc người dùng đang gõ, đang chơi, vừa bấm làm việc khác, hoặc ngay đầu một nội dung.
- Interstitial **ngay sau một interstitial vừa đóng**, hoặc **sau mỗi thao tác**. AdMob: tối đa **1 interstitial / 2 thao tác người dùng** (tính cả nút Back).
- Quảng cáo toàn màn hình **không đóng được sau 15 giây** (trừ loại người dùng tự chọn xem / sau màn điểm số).
- Quảng cáo trên **màn hình khoá**, ngoài app (overlay), trong thông báo — trừ app có mục đích duy nhất là lock screen.
- Quảng cáo **giả giao diện** app/hệ thống (giống thông báo, cảnh báo, nút điều hướng); native ad **giấu nhãn** "Ad" hoặc AdChoices.
- Đặt ads **sát / đè lên nút bấm, bàn phím, vùng kéo** gây bấm nhầm; nội dung app chồng lên native ad.
- **Khuyến khích bấm quảng cáo** ("bấm vào quảng cáo để ủng hộ"), tự bấm, dùng người quen bấm. Rewarded thưởng cho việc **xem**, không cho việc **bấm**.
- Hiện app open ad **ngay trước/sau** một quảng cáo khác.
- Không có CMP được Google chứng nhận (TCF) cho người dùng EEA/UK/Thuỵ Sĩ.
- App hướng tới trẻ em (Families) dùng SDK/định dạng không được phép — phải dùng cấu hình child-directed và ad network được Families chứng nhận.

## 3. Bản đồ vị trí theo loại app [Khuyến nghị]

| Loại app | Banner | Interstitial | Rewarded | Native / App open |
|---|---|---|---|---|
| **Tiện ích** (máy tính, đèn pin, QR, chuyển đổi) | Neo dưới màn chính | Sau khi **xong việc** và người dùng xem kết quả (ví dụ quét QR xong → bấm quay lại danh sách) | Mở tính năng nâng cao 1 lần | App open nếu mở nhiều lần/ngày |
| **Đọc nội dung** (tin, truyện, công thức) | Inline giữa bài | Khi chuyển sang **bài/chương kế tiếp**, không mỗi bài | Đọc chương trước / bỏ chờ | Native trong danh sách, mỗi ~5–8 mục |
| **Công cụ sáng tạo** (chỉnh ảnh, video) | Màn danh sách/thư viện, **không** ở màn chỉnh sửa | Sau khi **xuất/lưu** thành công | Xuất chất lượng cao, bỏ watermark, filter premium | Không cần |
| **Game casual** | Màn menu/kết quả, không trong lúc chơi | Màn **kết quả**/hết level, trước màn level kế | Hồi sinh, nhân đôi thưởng, gợi ý | — |
| **Học tập / luyện thi** | Màn danh sách bài | Sau khi **hoàn thành** một bài/đề | Mở giải thích chi tiết, thêm lượt | Native ở danh sách |

Quy tắc chung: **không đặt quảng cáo ở màn người dùng đang tập trung** (soạn thảo, thanh toán, đăng nhập, onboarding, cài đặt quyền, màn lỗi) và **không ở 1–2 phiên đầu** của người dùng mới.

## 4. Tần suất & thời điểm [Khuyến nghị — chỉnh bằng A/B test]

| Tham số | Giá trị khởi điểm |
|---|---|
| Ân hạn người dùng mới | Không interstitial trong phiên đầu (hoặc 3 phút đầu) |
| Cooldown giữa 2 interstitial | ≥ 60–120 giây (Google từng gợi ý tối thiểu 2 phút) **và** ≥ 2 thao tác |
| Trần mỗi phiên | 3–4 interstitial / phiên |
| App open | Chỉ khi quay lại từ nền sau ≥ 30 giây; tối đa ~1 lần / 4 giờ; không khi đang có quảng cáo khác |
| Native trong feed | 1 quảng cáo / 5–8 mục nội dung, không ở vị trí đầu tiên |
| Rewarded | Không giới hạn cứng, nhưng phần thưởng phải đúng như đã hứa |

Đặt tất cả số này vào **Firebase Remote Config** để chỉnh không cần ra bản mới, và A/B test **tần suất trước, vị trí sau**.

## 5. Kiến trúc code bắt buộc

```
AdsConsentManager   -> UMP: requestConsentInfoUpdate → loadAndShowConsentFormIfRequired
                       → chỉ khi canRequestAds() == true mới MobileAds.initialize
                       → nút "Quyền riêng tư / Tuỳ chọn quảng cáo" trong Cài đặt (privacyOptionsRequirementStatus)
AdsPolicy (thuần Kotlin, có unit test)
                    -> canShowInterstitial(now, lastShownAt, actionsSinceLast, sessionCount, isPremium)
                       → nhận config từ Remote Config; mọi quy tắc tần suất nằm ở đây
InterstitialController / AppOpenController
                    -> preload trước, giữ 1 ad sẵn; hết hạn (app open ~4 giờ) thì tải lại;
                       không hiện khi chưa tải xong (không bắt người dùng chờ)
BannerAd (Composable)
                    -> AndroidView bọc AdView; kích thước adaptive theo độ rộng màn;
                       giữ chỗ cố định (tránh nhảy layout); destroy theo lifecycle
Entitlement         -> người dùng đã mua "Gỡ quảng cáo" (Play Billing) → tắt hết ads
```

Bắt buộc thêm:
- **Test ad unit ID** khi dev + đăng ký test device; ad unit thật để ở `BuildConfig`/flavor, không trộn.
- Dùng **Ad Inspector** để kiểm tra từng ad unit trước khi release.
- `app-ads.txt` trên website của nhà phát triển (khai trong Play Console).
- Khai **Data safety** trên Play: có thu Advertising ID, dùng cho quảng cáo. targetSdk 33+ cần quyền `com.google.android.gms.permission.AD_ID` (GMA SDK tự thêm; chỉ gỡ nếu app cho trẻ em).
- Cung cấp lựa chọn **trả phí để gỡ quảng cáo** — vừa tăng doanh thu vừa giảm đánh giá 1 sao.

## 6. Chỉ số theo dõi

Doanh thu: ARPDAU, eCPM theo định dạng, fill rate, show rate (ad đã tải / đã hiện).
Trải nghiệm: retention D1/D7, thời lượng phiên, tỉ lệ gỡ app, đánh giá có chữ "quảng cáo".
Nếu ARPDAU tăng nhưng D7 retention giảm → **giảm tần suất**, LTV mới là con số thật.

## 7. Checklist audit ads (bước 6) — chấm Pass / Partial / Fail

1. Không có interstitial/app open ở lúc mở app lần đầu, thoát app, nút Back thoát.
2. Interstitial chỉ ở điểm chuyển cảnh tự nhiên; có cooldown + trần phiên; ≤ 1 / 2 thao tác.
3. Không ads ở màn soạn thảo, thanh toán, đăng nhập, onboarding, màn lỗi.
4. Banner không đè nội dung/nút, không làm layout nhảy, đúng vùng insets edge-to-edge.
5. Native có nhãn "Quảng cáo" ≥ 15px + AdChoices, không giống nút điều hướng.
6. Rewarded: người dùng chủ động chọn; thưởng đúng như hứa; rewarded interstitial có màn từ chối.
7. UMP consent chạy trước khi tải ads; có lối vào thay đổi lựa chọn quyền riêng tư.
8. Test ID khi dev; ad unit thật chỉ ở bản release; Ad Inspector đã kiểm.
9. Có entitlement "gỡ quảng cáo" và được tôn trọng ở mọi chỗ hiện ads.
10. Mọi tham số tần suất nằm trong Remote Config; `AdsPolicy` có unit test cho các luật trên.

# Playbook kênh: Facebook Page & YouTube

Các mốc dưới đây là **mặc định khởi đầu**, không phải số liệu đo được của Page/kênh. Sau 4 tuần, dùng `ap pack report` / `ap fb posts` / `ap yt videos` để chỉnh theo số liệu thật.

## Lịch đăng mặc định (giờ VN)

| Kênh | Nhịp | Khung giờ khởi đầu |
|---|---|---|
| Web | 2 bài/tuần | 08:00 thứ Ba, thứ Năm |
| FB vi | Bài web + 3 bài lẻ/tuần | 11:30 hoặc 20:00 |
| FB en | Cùng bài web, đăng lệch | 20:00 VN (sáng ở Âu/Mỹ) |
| FB zh | Khi Page có khán giả Trung Quốc | 19:00–21:00 |
| YouTube video dài | 1/tuần | 19:00 thứ Sáu |
| YouTube Shorts | 2–3/tuần | 12:00 hoặc 19:00 |

Quy tắc: bài FB có link phải đăng **≥1h sau** giờ lên web (check chặn nếu sớm hơn). Facebook chỉ hẹn giờ trong 10 phút – 30 ngày.

## Bài Facebook (`fb/<lang>.txt`)

```
[Câu móc 1 dòng — câu hỏi hoặc điều bất ngờ]

[2–4 câu giá trị: 3 điểm chính của bài, mỗi điểm 1 dòng, có thể dùng 1 emoji đầu dòng]

[CTA: Đọc lịch trình đầy đủ 👇 / Nhắn tin để nhận báo giá]

#ThươngHiệu #ChủĐề #NgáchKhácHàng   (3–5 hashtag, lấy `hashtags` trong vuship.json làm thẻ đầu)
```

- 300–600 ký tự. Link không viết trong text khi đăng kèm ảnh — script tự thêm link cuối caption; bài chỉ có link → dùng bài link preview (bỏ `image`).
- Biến thể: carousel ảnh/Reels không qua script — tạo nội dung + ảnh rồi người dùng đăng tay, hoặc dùng `video` cho Reels/video dọc ngắn.
- Không hứa giá/ưu đãi ngoài facts. Không kêu gọi "share để nhận quà" (vi phạm chính sách Meta).

## YouTube

- **Video dài** (3–8 phút): hook 5 giây đầu, chương (00:00 …) trong mô tả, CTA đọc bài web `{web:<lang>}` + `cta` của dự án.
- **Shorts** (≤60s, dọc 9:16): cắt từ video dài hoặc dựng từ ảnh bài web + voice; tiêu đề có `#shorts`.
- Tiêu đề ≤70 ký tự hiển thị đầy đủ (giới hạn cứng 100), từ khoá đầu câu. Mô tả: 2 dòng đầu chứa từ khoá + link; sau đó chương, nguồn, hashtag (≤3).
- Tags: 8–15 thẻ, tổng ≤450 ký tự. Category theo `yt_category` trong vuship.json (22 People & Blogs, 19 Travel, 27 Education, 28 Science & Tech, 26 Howto & Style). `lang` theo ngôn ngữ thoại.
- Thumbnail 1280×720: chủ thể to, ≤5 từ, không giật tít sai nội dung.
- Dựng video: `/vu-media video` + `/vu-media audio`; dự án/máy có pipeline video riêng (ghi ở `video_pipeline` trong vuship.json) thì dùng lại.
- **Lưu ý API**: dự án Google Cloud chưa qua kiểm duyệt (audit) của YouTube → video upload bằng API bị khoá ở chế độ riêng tư. Cần đăng ký "YouTube API Services Audit" cho dự án, hoặc đặt video công khai thủ công trong Studio.

## Bình luận & tin nhắn

- `/vuship-fanpage comments` và `/vuship-youtube comments`: đọc bình luận mới → AI soạn trả lời theo giọng thương hiệu → người dùng duyệt cả lô → mới gửi. Câu hỏi giá/đặt hàng → hướng sang Messenger hoặc `cta.url`, không báo giá trên bình luận nếu không có facts.
- Không lưu tên/ID người bình luận vào file.

---
name: vu-media
description: Sản xuất hình ảnh, video, âm thanh, 3D và nhận diện thương hiệu (image: ảnh/concept/banner; logo: hướng logo; identity: bộ nhận diện/mockup; thumbnail: thumbnail YouTube; video: kế hoạch & kịch bản video, phim AI dài; motion: motion graphics theo nhịp, Remotion; audio: lời thoại/voice/âm thanh; 3d: cảnh Three.js; shader: hiệu ứng procedural; process: chuyển đổi media local bằng ffmpeg/imagemagick; analyze: phân tích ảnh/video).
---

# Vubuild Media — Ảnh, Video, Âm thanh, 3D, Thương hiệu

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Brief]                 -> Mục đích, kênh, kích thước/tỉ lệ, thời lượng, brand (màu, font, giọng), hạn chót
            │
            ▼
[2. Hướng sáng tạo (AI)]   -> 2–3 hướng: moodboard bằng lời, bố cục, màu, chuyển động, kịch bản/phân cảnh
            │                  🛑 DỪNG CHỜ NGƯỜI CHỌN hướng (chọn trước khi tốn tiền tạo media)
            ▼
[3. Sản xuất (AI/công cụ)] -> Theo chế độ; ưu tiên công cụ local/code (ffmpeg, Remotion, Three.js, SVG)
            │
            ▼
[4. Biến thể]              -> Các kích thước/tỉ lệ cần cho từng kênh (1:1, 9:16, 16:9…)
            │
            ▼
[5. Kiểm tra]              -> Đúng kích thước, chữ đọc được, đúng brand, không sai sự thật về sản phẩm
            │
            ▼
[6. Bàn giao]              -> Lưu media/<YYYY-MM-DD>-<slug>/ + danh sách file + prompt/nguồn đã dùng
```

## Các chế độ

| Chế độ | Đầu ra |
|---|---|
| `image` | Ảnh minh hoạ, concept, banner chiến dịch (nhiều biến thể kích thước) |
| `logo` | 3–5 hướng logo (SVG), giải thích ý nghĩa, phiên bản đơn sắc |
| `identity` | Bộ nhận diện: màu, font, cách dùng logo, mockup (danh thiếp, bao bì, mạng xã hội) |
| `thumbnail` | Thumbnail YouTube 1280×720, chữ ≤ 4 từ, 2–3 biến thể để A/B |
| `video` | Hook 3 giây, kịch bản, phân cảnh, shot list; phim dài: cấu trúc màn, nhân vật nhất quán |
| `motion` | Motion graphics khớp nhịp nhạc; video bằng code (Remotion) render được lặp lại |
| `audio` | Kịch bản lời thoại, chỉ đạo giọng, tạo voice/âm thanh bằng công cụ người dùng có |
| `3d` | Cảnh Three.js chạy trên web, có kiểm tra hiệu năng |
| `shader` | Hiệu ứng GLSL procedural, có ảnh chụp kiểm chứng |
| `process` | Cắt, ghép, nén, đổi định dạng, phụ đề — bằng ffmpeg/imagemagick local |
| `analyze` | Mô tả, trích nội dung, kiểm tra ảnh/video có sẵn |

## Quy tắc vận hành bắt buộc

1. **Dùng ảnh sản phẩm thật** khi nói về sản phẩm; không bịa ngoại hình, tính năng.
2. **Không mô phỏng thương hiệu, nhân vật, giọng nói của người/tổ chức thật** khi chưa có quyền.
3. **Dịch vụ tạo media trả phí** (ảnh AI, voice, video AI) → báo chi phí ước tính và hỏi trước khi gọi.
4. **Không ghi đè file gốc** khi `process`; luôn xuất ra file mới.

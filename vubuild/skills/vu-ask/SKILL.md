---
name: vu-ask
description: Hỏi đáp, tư vấn và tóm tắt có ngữ cảnh dự án (ask: trả lời kiến trúc/kỹ thuật có dẫn chứng file; advise: phản biện một hướng đi; sowat: chọn ưu tiên theo tác động; bro: nói lại câu trả lời trước thật dễ hiểu; sumup: tóm tắt việc đã làm; watzup: tình trạng công việc đang dở; level: chỉnh độ sâu giải thích; think: suy luận từng bước dựa trên bằng chứng). Không sửa file.
---

# Vubuild Ask — Hỏi, Tư vấn, Tóm tắt

Skill **chỉ đọc**: không sửa file, không chạy lệnh có tác dụng phụ.

## Sơ đồ luồng

```
[1. Xác định chế độ]   -> ask | advise | sowat | bro | sumup | watzup | level | think
            │
            ▼
[2. Thu bằng chứng]    -> Đọc file, git log/diff, plans/, docs liên quan
            │
            ▼
[3. Trả lời]           -> Ngắn, có dẫn chứng file:dòng; tách BẰNG CHỨNG và SUY LUẬN
            │
            ▼
[4. Gợi ý bước tiếp]   -> 1 skill vu-* phù hợp (nếu có việc cần làm)
```

## Các chế độ

| Chế độ | Dùng khi | Đầu ra |
|---|---|---|
| `ask "<câu hỏi>"` (mặc định) | Hỏi về code, kiến trúc, API | Câu trả lời + dẫn chứng file |
| `advise "<hướng đi>"` | Muốn ý kiến độc lập trước khi chọn | Điểm mạnh, rủi ro, điều kiện để đúng, khuyến nghị |
| `sowat "<danh sách việc>"` | Cần chọn làm gì trước | Bảng tác động × công sức × rủi ro → thứ tự ưu tiên |
| `bro` | Câu trả lời trước khó hiểu | Nói lại bằng lời thường, ví dụ đời thường, ≤ 8 câu |
| `sumup` | Kết thúc một đợt làm việc | Đã làm / bằng chứng kiểm tra / còn mở — chỉ những gì có bằng chứng |
| `watzup` | Quay lại dự án sau một thời gian | Nhánh, thay đổi chưa commit, PR mở, plan đang dở |
| `level <1-5>` | Muốn giải thích nông/sâu hơn | 1 = người mới, 5 = chuyên gia; áp dụng cho các câu trả lời sau |
| `think "<vấn đề>"` | Vấn đề khó cần suy luận kỹ | Giả thuyết → bằng chứng ủng hộ/bác bỏ → kết luận + độ chắc chắn |

## Quy tắc vận hành bắt buộc

1. **Không bịa.** Không tìm thấy bằng chứng → nói "chưa thấy trong repo" và chỉ cách kiểm tra.
2. **`sumup` và `watzup` chỉ nêu việc có bằng chứng** (commit, diff, output test). Việc chưa kiểm chứng ghi rõ "chưa kiểm chứng".
3. **`advise` không thay thế duyệt plan hay review** — chỉ là ý kiến tham khảo.
4. Nếu câu hỏi dẫn tới việc cần làm, kết thúc bằng `Bước tiếp theo: /vu-<skill> "<input>"`.

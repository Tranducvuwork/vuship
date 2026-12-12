---
name: vu-test
description: Xây và cải thiện bộ test (run: chạy kiểm tra hiện có; create: viết bộ test mới; update: cập nhật test sau khi đổi hành vi; audit: tìm test yếu; optimize: giảm thời gian/chi phí CI; ui: test giao diện web trên trình duyệt; scenario: mở rộng edge case; predict: dự đoán chỗ vỡ của thay đổi rủi ro; loop: lặp cải thiện một chỉ số đo được). Không hạ assertion hay xoá test để cho pass.
---

# Vubuild Test — Kiểm thử & Cải thiện bộ test

## Sơ đồ luồng 5 bước bắt buộc

```
[1. Khảo sát]              -> Framework test, lệnh chạy, coverage, CI, test chậm/flaky
            │
            ▼
[2. Chọn chế độ]           -> run | create | update | audit | optimize | ui | scenario | predict | loop
            │
            ▼
[3. Thực hiện (AI)]        -> Theo bảng chế độ bên dưới
            │
            ▼
[4. Chạy & đo]             -> Kết quả pass/fail, thời gian, coverage trước/sau
            │
            ▼
[5. Báo cáo]               -> Lệnh đã chạy, số liệu, test thêm/sửa, việc còn lại
```

## Các chế độ

| Chế độ | Việc làm |
|---|---|
| `run` (mặc định) | typecheck → lint → build → test; báo đúng output lỗi |
| `create "<phạm vi>"` | Viết test theo hành vi (không theo chi tiết cài đặt): đường chính, lỗi, biên |
| `update` | Hành vi đã đổi có chủ đích → cập nhật test, giải thích từng thay đổi |
| `audit` | Chỉ báo cáo: test không assert gì, mock quá mức, test trùng, vùng thiếu test |
| `optimize` | Song song hoá, cache, tách test chậm — không giảm độ phủ |
| `ui <url>` | Mở trình duyệt: luồng chính, form, responsive, console, a11y cơ bản |
| `scenario "<tính năng>"` | Liệt kê edge case: rỗng, lớn, Unicode, đồng thời, mạng lỗi, quyền, múi giờ |
| `predict "<thay đổi>"` | Trước khi làm: chỗ nào dễ vỡ, ai phụ thuộc, test nào cần có |
| `loop "<chỉ số>"` | Lặp: đo → thay đổi nhỏ → đo lại; dừng khi đạt mục tiêu hoặc hết số vòng |

## Quy tắc vận hành bắt buộc

1. **Không xoá test, không `skip`, không nới assertion** để làm xanh. Test sai thật thì giải thích vì sao và hỏi trước.
2. **Test flaky:** tìm nguyên nhân (thời gian, thứ tự, mạng), không chỉ thêm retry.
3. **`loop` phải có điểm dừng:** số vòng tối đa và mục tiêu cụ thể; báo cáo số liệu mỗi vòng.
4. Không tìm được lệnh test → hỏi người dùng, không tự cài framework mới.

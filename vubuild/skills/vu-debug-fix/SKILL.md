---
name: vu-debug-fix
description: Chứng minh nguyên nhân gốc rồi sửa lỗi (Tái hiện lỗi -> Truy vết & tách bằng chứng khỏi giả thuyết -> Chốt root cause -> Người duyệt hướng sửa -> Viết regression test fail -> Sửa tối thiểu -> Chạy lại toàn bộ test). Dùng khi có bug, test fail, build lỗi, stack trace, hoặc hiệu năng giảm.
---

# Vubuild Debug & Fix — Từ triệu chứng đến bản sửa đã kiểm chứng

## Sơ đồ luồng 7 bước bắt buộc

```
[1. Tái hiện (AI)]          -> Tạo bước tái hiện tối thiểu (lệnh, test, request). Không tái hiện được → báo ngay
            │
            ▼
[2. Truy vết (AI)]          -> Lần theo đường lỗi; ghi log/print tạm; tách BẰNG CHỨNG và GIẢ THUYẾT
            │
            ▼
[3. Chốt root cause]        -> Nguyên nhân khả dĩ nhất + bằng chứng + phép thử có thể bác bỏ nó
            │
            ▼
[4. Người duyệt hướng sửa]  -> DỪNG CHỜ NGƯỜI DUYỆT (bỏ qua với --quick cho lỗi typo/lint/type)
            │
            ▼
[5. Regression test]        -> Viết test tái hiện lỗi, xác nhận test FAIL trước khi sửa
            │
            ▼
[6. Sửa tối thiểu (AI)]     -> Chỉ sửa đúng nguyên nhân; giữ nguyên contract/API; xoá log tạm
            │
            ▼
[7. Kiểm chứng]             -> Test mới PASS + toàn bộ test liên quan PASS → handoff
```

## Quy tắc vận hành bắt buộc

1. **Không đoán rồi sửa.** Chưa có bằng chứng root cause thì không được sửa code production.
2. **Handoff từ debug sang fix (Bước 3) theo mẫu:**
   ```
   Lỗi quan sát được:
   Cách tái hiện tối thiểu:
   Root cause + bằng chứng:
   Phạm vi bị ảnh hưởng / không bị ảnh hưởng:
   Regression test cần có:
   Phạm vi được phép sửa:
   Điều còn chưa chắc:
   ```
3. **Sửa ở gốc, không sửa ở triệu chứng** — không bọc try/catch nuốt lỗi, không tắt test, không hạ assertion.
4. **Không commit, không deploy** trừ khi người dùng yêu cầu rõ.
5. **Kết thúc bằng:** kết quả test trước/sau, file thay đổi, và `Bước tiếp theo: /vu-review`.

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `--debug-only` | Dừng sau Bước 3, chỉ trả về chẩn đoán |
| `--quick` | Lỗi nhỏ (typo, lint, type): bỏ qua Bước 4 |
| `--review` | Dừng chờ người dùng sau mỗi bước lớn |

---
name: vu-review
description: Kiểm thử độc lập và review rủi ro trước khi giao (Xác định phạm vi diff -> Chạy type/lint/build/test -> Test UI nếu là web -> Review đúng/sai, bảo mật, edge case so với plan -> Xếp hạng phát hiện -> Kết luận Sẵn sàng / Cần sửa). Dùng sau vu-cook hoặc vu-debug-fix, hoặc để review một PR/nhánh.
---

# Vubuild Review — Test & Review trước khi ship

Skill này đóng vai **người kiểm tra độc lập**: không tin báo cáo của bước trước, tự chạy và tự đọc lại.

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Xác định phạm vi]       -> --pending (chưa commit) | <nhánh> | PR <số>; đọc plan/contract nếu có
            │
            ▼
[2. Chạy kiểm tra máy]      -> typecheck → lint → build → test (dùng lệnh có sẵn của dự án)
            │
            ▼
[3. Test UI (nếu web)]      -> Mở trang bằng trình duyệt: luồng chính, responsive, form, console lỗi
            │
            ▼
[4. Review code (AI)]       -> Đúng/sai logic, edge case, bảo mật (auth, input, secrets), so với acceptance criteria
            │
            ▼
[5. Xếp hạng phát hiện]     -> Nghiêm trọng / Nên sửa / Nhỏ — mỗi mục có file:dòng + cách tái hiện
            │
            ▼
[6. Kết luận]               -> SẴN SÀNG → /vu-ship   |   CẦN SỬA → DỪNG CHỜ NGƯỜI QUYẾT sửa mục nào
```

## Quy tắc vận hành bắt buộc

1. **Chỉ báo lỗi có bằng chứng** (output lệnh, dòng code, kịch bản tái hiện). Không liệt kê ý kiến chung chung.
2. **Không tự sửa** trong lúc review, trừ khi người dùng chọn `--fix` hoặc đồng ý ở Bước 6.
3. **Thay đổi nhạy cảm** (auth, thanh toán, API công khai, secrets, migration, hạ tầng) → bắt buộc có mục review bảo mật riêng.
4. **Mẫu báo cáo:**
   ```
   Phạm vi:       <diff/nhánh/PR>
   Kiểm tra máy:  typecheck ✓/✗ · lint ✓/✗ · build ✓/✗ · test x/y pass
   Phát hiện:
     [Nghiêm trọng] file:dòng — mô tả — cách tái hiện
     [Nên sửa]      ...
     [Nhỏ]          ...
   Đối chiếu acceptance criteria: <từng mục ✓/✗>
   Kết luận:      SẴN SÀNG | CẦN SỬA
   ```

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `--pending` | Review thay đổi chưa commit/chưa push (mặc định) |
| `pr <số>` | Review một Pull Request bằng `gh` |
| `--fix` | Sau khi báo cáo, sửa các mục Nghiêm trọng + Nên sửa |
| `--security` | Thêm threat-model và quét secrets/dependency |

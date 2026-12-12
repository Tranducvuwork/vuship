---
name: vu-security
description: Mô hình hoá mối đe doạ và khắc phục lỗ hổng trong code của chính người dùng (threat: threat-model tính năng; audit: rà soát OWASP trong code; secrets: quét secrets lọt; deps: kiểm tra dependency có lỗ hổng; red-team: tự tấn công logic theo vòng lặp và sửa; intel: tra cứu thông tin mối đe doạ công khai). Chỉ làm việc trên code/hệ thống người dùng sở hữu hoặc được phép.
---

# Vubuild Security — Threat-model & Remediate

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Phạm vi]               -> Xác nhận code/hệ thống thuộc người dùng; chọn chế độ; liệt kê tài sản cần bảo vệ
            │
            ▼
[2. Threat model]          -> Ai tấn công, điểm vào (API, form, upload, webhook), ranh giới tin cậy, dữ liệu nhạy cảm
            │
            ▼
[3. Rà soát (AI)]          -> Auth/phân quyền, injection, XSS, SSRF, CSRF, IDOR, upload, secrets, dependency, cấu hình
            │
            ▼
[4. Xếp hạng phát hiện]    -> Nghiêm trọng / Cao / Trung bình / Thấp — có file:dòng + kịch bản khai thác + cách sửa
            │                  🛑 DỪNG CHỜ NGƯỜI QUYẾT sửa mục nào
            ▼
[5. Sửa + test âm]         -> Mỗi bản sửa kèm test chứng minh tấn công bị chặn
            │
            ▼
[6. Kiểm tra lại]          -> Chạy lại rà soát trên diff đã sửa; báo cáo trước/sau
```

## Các chế độ

| Chế độ | Trọng tâm |
|---|---|
| `threat <tính năng>` | Threat model trước khi xây (auth, payment, API công khai, migration, hạ tầng) |
| `audit` (mặc định) | Rà soát code theo OWASP Top 10 |
| `secrets` | Secrets trong code, config, git history |
| `deps` | Dependency có CVE (`npm audit`, `pip-audit`…), đề xuất nâng cấp an toàn |
| `red-team --iterations N` | Lặp N vòng: tìm lỗi logic → sửa → thử lại |
| `intel "<chủ đề>"` | Tóm tắt thông tin mối đe doạ công khai có nguồn (phục vụ phòng thủ) |

## Quy tắc vận hành bắt buộc

1. **Chỉ phân tích code trong repo và hệ thống local/test của người dùng.** Không quét, không tấn công hệ thống bên ngoài.
2. **Không tạo mã khai thác vũ khí hoá**; kịch bản khai thác chỉ ở mức đủ để hiểu và viết test.
3. **Mỗi phát hiện phải có bằng chứng** (dòng code, input cụ thể). Không liệt kê rủi ro lý thuyết chung chung.
4. Không tắt cơ chế bảo vệ để "test cho dễ".

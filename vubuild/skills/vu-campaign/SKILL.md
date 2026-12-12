---
name: vu-campaign
description: Lên kế hoạch và vận hành chiến dịch (campaign: kế hoạch & review chiến dịch; launch: ra mắt theo phase; ads: thiết kế chiến dịch quảng cáo trả phí; ads-ops: vận hành quảng cáo an toàn — ngân sách, tối ưu, tạm dừng; affiliate: thiết kế chương trình affiliate; referral: chương trình giới thiệu; playbook: điều phối một playbook marketing nhiều bước). Mọi việc chi tiền, bật quảng cáo, đổi ngân sách phải được người dùng duyệt riêng.
---

# Vubuild Campaign — Chiến dịch, Quảng cáo, Affiliate, Referral

## Sơ đồ luồng 6 bước bắt buộc

```
[1. Đầu vào]               -> Plan/bằng chứng đã duyệt (từ /vu-mkt-strategy), mục tiêu, ngân sách, thời gian, KPI
            │
            ▼
[2. Thiết kế chiến dịch]   -> Phase, kênh, audience, thông điệp, tài sản cần, ngân sách theo kênh, cách đo
            │
            ▼
[3. Người duyệt kế hoạch]  -> 🛑 DỪNG CHỜ NGƯỜI DUYỆT trước khi sản xuất tài sản (chọn trước khi tốn tiền!)
            │
            ▼
[4. Danh sách tài sản]     -> Brief cho /vu-content (copy, email, social) và /vu-media (ảnh, video)
            │
            ▼
[5. Người duyệt chi tiền]  -> 🛑 DỪNG CHỜ NGƯỜI QUYẾT: bật quảng cáo / đổi ngân sách / trả hoa hồng — từng việc
            │
            ▼
[6. Theo dõi & Tối ưu]     -> So KPI với mục tiêu → đề xuất tăng/giảm/tạm dừng → /vu-cro-analytics
```

## Các chế độ

| Chế độ | Đầu ra |
|---|---|
| `campaign` (mặc định) | Kế hoạch chiến dịch: mục tiêu, kênh, lịch, ngân sách, KPI, rủi ro |
| `launch "<sản phẩm>"` | Phase ra mắt (trước / ngày ra mắt / sau), cổng sẵn sàng, theo dõi sau ra mắt |
| `ads` | Cấu trúc chiến dịch, nhóm quảng cáo, targeting, mẫu quảng cáo, ngân sách thử nghiệm |
| `ads-ops` | Đọc số liệu → đề xuất thay đổi kèm lý do; chỉ thực hiện sau khi được duyệt |
| `affiliate` | Mức hoa hồng, điều khoản, tài liệu cho đối tác, cách theo dõi, chống gian lận |
| `referral` | Phần thưởng hai chiều, luồng giới thiệu, giới hạn, đo lường |
| `playbook "<mục tiêu>"` | Chuỗi bước marketing: skill nào, thứ tự, cổng duyệt, đầu ra mỗi bước |

## Quy tắc vận hành bắt buộc

1. **Không tự bật, tăng ngân sách hay tạo quảng cáo trên nền tảng thật.** Chỉ đề xuất; người dùng duyệt từng hành động.
2. **Quảng cáo phải đúng sự thật** và tuân chính sách nền tảng: không cam kết tuyệt đối, không claim sức khoẻ/tài chính không có căn cứ.
3. **Affiliate/referral:** điều khoản rõ ràng, công bố quan hệ affiliate theo quy định.
4. Mọi con số ngân sách và KPI dự kiến ghi rõ là **giả định**.

# Kiến trúc

## Hiện tại

```
Founder ── duyệt, gửi chào hàng, giữ tài khoản và tiền
   │
Claude Code ── một model, nhiều vai trò theo AGENTS.md
   │
   ├── business/   cơ hội, thử nghiệm, bằng chứng
   ├── amm/        chấm điểm, sổ cái, kiểm soát chi, báo cáo
   ├── audit/      công cụ giao hàng cho E01
   └── governance/ hạn mức và phê duyệt của Founder
```

Trạng thái nằm trong file và Git, nên có thể tiếp tục sau khi khởi động lại mà không cần máy chủ.

## Quyết định

| ID | Quyết định | Lý do |
|---|---|---|
| AD-01 | Chưa tạo agent, dashboard, database, scheduler riêng | Chưa có doanh thu; chưa có dữ liệu để hiển thị |
| AD-02 | Python thuần, không thư viện ngoài | $0, ít bảo trì |
| AD-03 | Sổ cái JSONL, số nguyên cent, chuỗi hash | Dễ kiểm tra, tránh sai số |
| AD-04 | Chưa tích hợp API sàn hoặc thanh toán | Chưa có tài khoản và khối lượng giao dịch |
| AD-05 | Công cụ quét chạy cục bộ, không gửi mã khách ra ngoài; không in khóa bí mật | Bảo mật dữ liệu khách |

Bước quét chạy cục bộ. Nếu dùng dịch vụ AI để đọc mã khách thì phải có sự đồng ý của khách.

## Khi nào xây thêm

| Thành phần | Điều kiện |
|---|---|
| Lịch chạy hằng ngày | E01 hoặc E02 đã hoạt động, có dữ liệu để báo cáo |
| Dashboard | Có từ 2 nguồn thu hoặc 20 giao dịch |
| Database | Nhiều tiến trình cùng ghi, hoặc trên 1.000 giao dịch |
| Agent riêng | Một vai trò có quy trình lặp lại đã sinh lời |

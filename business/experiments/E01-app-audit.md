# E01: Kiểm tra bảo mật app Lovable/Supabase

> **Tạm dừng 24/12/2026:** cần Founder vận hành thường xuyên. Tài liệu giữ lại để dùng khi điều kiện thay đổi.

**Giả thuyết:** người không chuyên đã dựng app bằng AI sẽ trả ít nhất $49 để biết app có lộ dữ liệu không trước khi ra mắt.

| Quyết định | Điều kiện (tính từ ngày gig được duyệt) |
|---|---|
| Mở rộng | Từ 2 đơn trả tiền trong 30 ngày |
| Sửa tiêu đề/ảnh/giá một lần | Sau 14 ngày: trên 100 lượt hiển thị, chưa có tin nhắn |
| Dừng | Sau 30 ngày: 0 đơn, hoặc trên 4 giờ Founder cho mỗi đơn $49 |

**Kinh tế:** Fiverr thu 20% [S25]. $49 còn $39,20, trước phí rút tiền. Một đơn mỗi tháng đủ bù Claude Pro $20.

## Nội dung gig (dán vào Fiverr)

**Title:** I will audit your Lovable or Supabase app for data leaks and RLS issues

**Description:**

> Built your app with Lovable, Bolt, Cursor or Claude Code? Before real users sign up, find out whether they could read each other's data.
>
> You get a plain-English report covering:
> - Tables without Row Level Security
> - Policies that let anyone edit or delete data
> - Secret keys exposed in your code or browser bundle
> - Risky database functions
> - Migrations that miss the table grants Supabase now requires
>
> Every finding has the exact file and line, why it matters, and how to fix it.
>
> I use automated and AI-assisted checks, then review each finding by hand. I need read-only access to your code. Please do not send passwords, production keys or customer data.
>
> This is a code review, not a penetration test, and no review can promise zero vulnerabilities. I only review apps you own or are authorised to have tested.

| | Basic | Standard | Premium |
|---|---|---|---|
| Giá thử nghiệm | $49 | $129 | $299 |
| Nội dung | Báo cáo, tối đa 20 bảng | Báo cáo + vá tối đa 5 lỗi | Báo cáo + vá tối đa 15 lỗi + kiểm tra lại |
| Thời gian | 2 ngày | 4 ngày | 7 ngày |

Chỉ mở Standard và Premium khi Founder tự kiểm tra được bản vá.

**Câu hỏi trước khi nhận đơn:** 1) Are you the owner, or authorised to have it tested? 2) Which tool built it? 3) How many tables? 4) Is it live with real users?

**Ảnh mẫu:** dùng [sample_report.md](../../audit/examples/sample_report.md), ghi rõ "Demo app". Không trình bày như khách thật.

## Quy trình giao hàng

1. Lưu xác nhận quyền sở hữu; tải mã vào `private/` hoặc ngoài repo.
2. Chạy `python3 -m audit.scan <thư mục> --name "<tên>"`.
3. Đọc từng phát hiện, bỏ báo động giả. **Kiểm tra tay** quyền `GRANT`, storage bucket, edge function và luồng thanh toán: công cụ chưa quét các phần này.
4. Founder duyệt rồi giao qua Fiverr. Xóa mã khách sau 14 ngày.

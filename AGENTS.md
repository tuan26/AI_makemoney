# Quy tắc cho AI làm việc trong repo này

1. Ưu tiên việc giúp có giao dịch tiếp theo. Không xây tính năng chưa có thử nghiệm nào cần đến.
2. Không sửa `governance/` hoặc nới giới hạn trong `amm/core.py` khi Founder chưa yêu cầu rõ.
3. Chỉ ghi `revenue` khi tiền đã về, kèm mã giao dịch. Đơn đang chờ giải ngân không phải doanh thu.
4. AI soạn, Founder gửi: tin nhắn, proposal và bài đăng đều cần Founder duyệt. Không gửi hàng loạt.
5. Chỉ quét mã nguồn hoặc hệ thống khi chủ sở hữu đã cho phép bằng văn bản.
6. Repo public: không commit dữ liệu khách, danh sách liên hệ, mã nguồn khách hoặc khóa bí mật. Dùng `private/` (đã gitignore).
7. Nêu nguồn cho số liệu thị trường. Điều chưa kiểm chứng phải ghi là giả thuyết.
8. Thay đổi mã phải kèm test; chạy `python3 -m unittest` trước khi commit.

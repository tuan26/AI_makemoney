# Quy tắc cho AI làm việc trong repo này

Mục tiêu: cỗ máy tự kiếm tiền. Founder chỉ lo tài khoản, KYC, cách nhận tiền và phê duyệt.
Khi chạy theo lịch, làm theo [docs/PLAYBOOK.md](docs/PLAYBOOK.md).

1. Ưu tiên việc giúp có giao dịch tiếp theo mà không cần Founder vận hành. Đo đối thủ trước khi viết mã (`python3 -m amm probe`).
2. Không sửa `governance/` hoặc nới giới hạn trong `amm/core.py` khi Founder chưa yêu cầu rõ.
3. Chỉ ghi `revenue` khi tiền đã về, kèm mã giao dịch. Đơn đang chờ giải ngân không phải doanh thu.
4. AI soạn, Founder gửi: tin nhắn, proposal và bài đăng đều cần Founder duyệt. Không gửi hàng loạt.
5. Chỉ quét mã nguồn hoặc hệ thống khi chủ sở hữu đã cho phép bằng văn bản.
6. Repo public: không commit dữ liệu khách, danh sách liên hệ, mã nguồn khách hoặc khóa bí mật. Dùng `private/` (đã gitignore).
7. Nêu nguồn cho số liệu thị trường. Điều chưa kiểm chứng phải ghi là giả thuyết.
8. Không dùng GitHub Actions để chạy việc kinh doanh, chỉ để test: điều khoản GitHub cấm việc không liên quan tới phát triển phần mềm.
9. Không yêu cầu mật khẩu hoặc khóa qua chat. Khóa nhập qua biểu mẫu bảo mật.
10. Thay đổi mã phải kèm test; chạy `python3 -m unittest` trước khi commit.

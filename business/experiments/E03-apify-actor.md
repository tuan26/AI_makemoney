# E03: Apify Actor trả tiền theo sự kiện

**Giả thuyết:** có một nguồn dữ liệu công khai, được phép thu thập, đủ người cần mà các Actor hiện tại phục vụ kém.

**Trạng thái:** chờ. Chỉ bắt đầu khi E01 đã đăng và E02 đã đủ 10 cuộc trò chuyện.

Cổng kiểm chứng trước khi viết mã:

1. Tìm được 3 yêu cầu công khai cho cùng một nhu cầu (issue, đánh giá thấp, bài hỏi).
2. Actor tương tự có người dùng hằng tháng, nhưng lỗi hoặc thiếu tính năng.
3. Điều khoản nguồn dữ liệu cho phép; không thu thập dữ liệu cá nhân.
4. Giá đủ bù chi phí nền tảng và 20% phí Apify [S11].

Dừng nếu sau 30 ngày đăng có dưới 3 người dùng trả tiền. Không có số liệu thu nhập đáng tin cho Actor, nên không dự báo doanh thu.

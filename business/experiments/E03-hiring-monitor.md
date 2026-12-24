# E03: Company Hiring Monitor (Apify)

**Trạng thái:** đã xây, chờ tài khoản Apify. Mã: [products/hiring-monitor](../../products/hiring-monitor).

**Giả thuyết:** đội bán hàng và tuyển dụng trả tiền để biết công ty mục tiêu vừa mở hoặc đóng vị trí nào.

## Bằng chứng (đo 24/12/2026 qua API Apify Store)

| Đối thủ | Người dùng 30 ngày | Giá mỗi việc |
|---|---:|---:|
| fantastic-jobs/career-site-job-listing-api | 1.654 | $0,012 |
| jobo.world/ats-jobs-api | 466 | $0,004 |
| factpipe/ats-jobs-feed | 258 | $0,007 |
| yugenox/ats-jobs-search (chưa có đánh giá, 3 nền tảng) | 253 | $0,002 |
| Ngách "ats jobs": hạng 10 / hạng 25 / trung vị | 34 / 3 / 2 | |

**Phản biện:** `yugenox` cũng có chế độ chỉ trả thay đổi. Điểm khác của ta là bản tóm tắt tín hiệu theo công ty (tăng trưởng, phòng ban lần đầu xuất hiện). Trung vị 2 người dùng nghĩa là kết quả dễ xảy ra nhất là gần như không có khách.

## Giá đề xuất (chờ Founder duyệt)

| Sự kiện | Giá |
|---|---:|
| `company-checked` | $0,005 |
| `job` | $0,003 |
| `apify-actor-start` | mặc định của Apify |

**Không bật** `apify-default-dataset-item`: khách sẽ bị tính tiền hai lần.

Ví dụ: một khách theo dõi 100 công ty mỗi ngày trả khoảng $15/tháng, ta nhận khoảng $12 trước chi phí chạy. Cần khoảng 2 khách như vậy để bù Claude Pro $20.

## Quyền dùng nguồn dữ liệu

| Nguồn | Tình trạng |
|---|---|
| Greenhouse | Tài liệu ghi các lệnh đọc công khai, không cần đăng nhập |
| Lever | Tài liệu ghi việc đã đăng "may be scraped by third parties" ([nguồn](https://github.com/lever/postings-api)) |
| Ashby | **Chưa rõ.** API không cần khóa, nhưng tài liệu mô tả nó dành cho tổ chức tự lấy việc của mình ([nguồn](https://developers.ashbyhq.com/docs/public-job-posting-api)). Nhiều Actor khác đang dùng, nhưng đó không phải là sự cho phép |

## Kiểm thử đã làm

- Dữ liệu thật: GitLab 243 việc (Greenhouse), Palantir 315 (Lever), Ramp 178 (Ashby).
- Giả lập việc mới và việc đóng bằng cách sửa ảnh chụp lần trước: phát hiện đủ, chạy lại không báo trùng.
- Chạm giới hạn chi tiêu giữa chừng: phần chưa giao được trả ở lần sau.
- Chưa thử: build và chạy trên máy chủ Apify.

## Quyết định

| Khi nào | Điều kiện | Hành động |
|---|---|---|
| 30 ngày sau khi đăng | Dưới 3 người dùng trả tiền | Sửa tiêu đề, mô tả, ví dụ một lần |
| Bất kỳ lúc nào | 2 lần nhận tiền | Mở rộng thêm nhà cung cấp |
| 90 ngày sau khi đăng | Chưa đạt 2 lần nhận tiền | Dừng (engine tự đánh dấu) |

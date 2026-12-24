# E03: Lever Hiring Monitor (Apify)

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

## Lợi nhuận sau mọi khoản phí

Chi phí mỗi công ty khoảng $0,0002: tải dữ liệu nén 0,1–1,2 MB ($0,20/GB), một lần ghi trạng thái ($0,05/1.000) và khoảng 1 giây máy 512 MB. Đây là **ước tính** từ đo trên máy của tôi và [bảng giá Apify](https://docs.apify.com/actors/monetize/pricing-and-costs), chưa đo trên Apify.

| Mỗi tháng | 1 khách | 2 khách | 5 khách |
|---|---:|---:|---:|
| Doanh thu (100 công ty mỗi ngày, 600 thay đổi) | $16,80 | $33,60 | $84,00 |
| Apify giữ 20% | −$3,36 | −$6,72 | −$16,80 |
| Chi phí chạy | −$0,60 | −$1,20 | −$3,00 |
| PayPal rút về VN (60.000 VND, khoảng $2,30) | −$2,30 | −$2,30 | −$2,30 |
| **Còn lại, chưa tính phí đổi tiền** | **$10,54** | **$23,38** | **$61,90** |

- Một khách chưa đủ mức rút $20, nên tiền dồn sang tháng sau.
- Cần 2 khách trả tiền để bù Claude Pro $20.
- Khách dùng gói Apify miễn phí không tạo doanh thu.

**Triển vọng thấp.** Mười sản phẩm theo dõi thay đổi đứng đầu trên Apify chỉ có 1–2 người dùng trong 30 ngày (`amm probe "lever job monitor"`, 24/12/2026). Sản phẩm liệt kê việc làm có tới 258 người dùng nhưng cần nhiều nguồn. Vì vậy: đăng vì chi phí bằng 0, không đầu tư thêm công cho tới khi có người dùng thật.

## Quyền dùng nguồn dữ liệu

| Nguồn | Căn cứ | Quyết định |
|---|---|---|
| Lever | Tài liệu ghi việc đã đăng "may be scraped by third parties" ([nguồn](https://github.com/lever/postings-api)) | Giữ |
| Greenhouse | API đọc công khai nhưng không có câu nào cho phép bên thứ ba dùng thương mại; đã đọc [tài liệu API](https://docs.greenhouse.io/job-board.html) và [trang pháp lý](https://www.greenhouse.com/legal) | **Đã bỏ 24/12/2026** theo chỉ đạo của Founder |
| Ashby | Tài liệu và điều khoản không có câu nào cho phép dùng lại ([tài liệu](https://developers.ashbyhq.com/docs/public-job-posting-api), [điều khoản](https://www.ashbyhq.com/resources/terms)) | **Đã bỏ** |

Đây là đánh giá của AI, không phải tư vấn pháp lý.

## Tăng khả năng xuất hiện

Theo [tài liệu Apify](https://docs.apify.com/actors/publishing/quality-score), điểm chất lượng ảnh hưởng thứ hạng. Phần đã làm: quyền hạn chế, mô tả và lược đồ thống nhất, giá theo sự kiện, câu hỏi thường gặp, ví dụ chi phí. Phần cần khách thật: độ ổn định, số người dùng quay lại, đánh giá.

- Tiêu đề: `Lever Hiring Monitor: New & Closed Jobs`.
- Từ khóa trong mô tả: hiring signals, Lever, job changes.
- Giá giảm cho nhóm Bronze, Silver, Gold để tăng điểm giá.

## Kéo người dùng thật, không nhắn tin hàng loạt

| Cách | Trạng thái |
|---|---|
| Tìm kiếm trong Apify Store và máy chủ MCP cho AI agent | Tự có khi đăng |
| 3 cấu hình mẫu công khai: khách hàng tiềm năng, tuyển dụng, theo dõi danh mục đầu tư | Làm sau khi có tài khoản |
| Bài hướng dẫn có số liệu tuyển dụng thật, đăng DEV hoặc blog | Cần Founder duyệt. DEV cấm bài AI quảng bá sản phẩm, nên bài phải có ích độc lập |

## Kiểm thử đã làm

- Dữ liệu thật ngày 24/12/2026: Palantir 315 việc.
- 17 mức hạn chi từ 0 đến đủ: không bao giờ vượt hạn, không mất và không tính trùng việc nào ở lần chạy sau.
- Lỗi, tên trùng và lần chạy nền không bị tính tiền phần việc.
- Chưa thử: build và chạy trên máy chủ Apify.

## Quyết định

| Khi nào | Điều kiện | Hành động |
|---|---|---|
| 30 ngày sau khi đăng | Dưới 3 người dùng trả tiền | Sửa tiêu đề, mô tả, ví dụ một lần |
| Bất kỳ lúc nào | 2 lần nhận tiền | Mở rộng thêm nhà cung cấp |
| 90 ngày sau khi đăng | Không phát sinh doanh thu | Dừng. Nếu đang chờ Apify trả tiền thì tiếp tục |

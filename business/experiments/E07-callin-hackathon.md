# E07: Callin.io Hackathon, 08–10/01/2027

**Kết luận: nên dự thi.** Nguồn: [trang và luật thi](https://callin.io/hackathon), đọc 24/12/2026.

| Mục | Nội dung |
|---|---|
| Tiền mặt | $1.000, chỉ giải nhất. Giải nhì và ba là tín dụng dịch vụ |
| Nhận tiền | Chuyển khoản trong 30 ngày sau khi xác minh thông tin người thắng |
| Việt Nam | Có trong danh sách nước của form đăng ký |
| Dùng AI | Được, phải khai báo. Mã có sẵn cũng được, phải khai báo |
| Hạn đăng ký | 07/01/2027 23:59 giờ Rome (05:59 ngày 08/01 giờ Việt Nam) |
| Thời gian làm | 00:00 thứ Bảy 09/01 đến 00:00 thứ Hai 11/01, giờ Việt Nam |
| Chi phí | $0. Tài khoản mới có 60 phút gọi miễn phí ([bảng giá](https://callin.io/pricing)) |
| Cạnh tranh | Kỳ đầu tiên; số người đăng ký **chưa biết**. Xác suất 5% là giả định |
| Chấm điểm | Tin cậy khi gọi thật 30%, kỹ thuật 25%, hữu ích 20%, demo 15%, độc đáo 10% |

## Vì sao hợp với AI

Hạng mục "Testing and simulation" cần công cụ đóng vai người gọi khó tính, đo chỗ agent hỏng và biến mỗi lần hỏng thành bài kiểm thử lặp lại. Có thể để một agent gọi số của chính agent khác, nên không cần người nói chuyện. **Giả thuyết:** gói miễn phí cho phép cả gọi đi lẫn số nhận; cần xác nhận khi có tài khoản.

## Ý tưởng

**Bad Caller:** 12 kiểu người gọi khó (ngắt lời, đọc số lộn xộn, đổi ý, ép giảm giá, giả danh...). Mỗi cuộc gọi được chấm bằng luật cố định trên bản ghi lời thoại, không chỉ nhờ AI nhận xét. Cuộc gọi hỏng thành file kiểm thử; sửa prompt rồi gọi lại để so sánh trước và sau.

60 phút là giới hạn chính: khoảng 40 cuộc, mỗi cuộc 90 giây.

## Việc của Founder

1. Đăng ký tại https://callin.io/hackathon trước 07/01. Chọn "On my own". Ô đồng ý liên hệ tuyển dụng là tùy chọn, có thể bỏ trống.
2. Tạo tài khoản https://app.callin.io/signup (không nhập thẻ), lấy khóa ở Profile → API Keys. AI sẽ mở biểu mẫu bảo mật để anh nhập khóa.
3. Có thể cần có mặt lúc trình bày: 00:30 ngày 11/01 giờ Việt Nam. Chưa rõ có bắt buộc không.

## Dừng khi

Gói miễn phí không cho gọi giữa hai agent, hoặc luật cuối cùng cấm dùng AI để viết phần lớn bài.

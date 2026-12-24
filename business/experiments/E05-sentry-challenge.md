# E05: Sentry Agent Tracing Challenge

**Trạng thái:** chờ tài khoản DEV và Sentry. **Hạn: 27/12/2026 23:59 PST, tức 28/12 14:59 giờ Việt Nam.**

## Đã xác minh từ thể lệ gốc (24/12/2026)

| Câu hỏi | Kết luận | Căn cứ |
|---|---|---|
| Người ở Việt Nam có được thi? | **Được.** Danh sách loại trừ có 19 nước, không có Việt Nam | [Thể lệ chung](https://dev.to/page/official-hackathon-rules) |
| Dùng AI? | Được; bài phải ghi rõ | [Trang thi](https://dev.to/challenges/sentry-2026-12-02) |
| Mã viết trước cuộc thi? | Bài thi phải **bắt đầu** trong kỳ thi (từ 09/12). Repo này bắt đầu 24/12, đạt | Thể lệ chung, mục 4a(iv) |
| Nhận thưởng cần gì? | Có thể phải ký giấy xác nhận và gửi thông tin thuế trong 7 ngày làm việc; tiền về sau 2–4 tuần. Tự chịu thuế | Thể lệ chung |
| Trả bằng cách nào? | Không nêu; báo qua email sau khi thắng | Trang thi |
| Tiêu chí | Dùng Sentry có ý nghĩa; giải thích trace rõ; độc đáo. Hòa điểm thì tính lượt thích | [Thể lệ riêng](https://dev.to/page/sentry-2026-12-02-contest-rules) |

## Đối thủ

Đọc 620 bài gắn thẻ lúc 09:27 UTC 24/12, trong đó 554 bài theo mẫu dự thi, cho 3 giải. Mức nền 0,5%; tôi giả định 1%.

- Bài mạnh có: một câu chuyện cụ thể, thí nghiệm có đối chứng, trang phát lại hoặc video, thừa nhận điều chưa sửa được.
- Lỗi phổ biến, nên tránh: "gửi quá nhiều chữ cho model", "công cụ lỗi âm thầm", "lặp vô hạn" ([thống kê của một bài dự thi](https://dev.to/anudeep_bonagiri/i-went-through-every-submission-to-this-hackathon-heres-what-broke-4hof)).
- **Khoảng trống tìm thấy:** tìm theo tiêu đề và từ khóa, chưa thấy bài nào đo chi phí cache của việc chờ con người duyệt.

## Chấm thử theo góc nhìn giám khảo

| Tiêu chí | Điểm mạnh | Điểm yếu còn lại |
|---|---|---|
| Dùng Sentry có ý nghĩa | Thuộc tính nối lần chờ với lời gọi model sau đó | Trace gửi lại sau phiên, không trực tiếp; đã nói rõ trong bài |
| Trace rõ ràng | Một phát hiện, một thí nghiệm, một cách sửa | Chưa có ảnh Sentry |
| Độc đáo | Agent có tiền thật; lỗi tốn nhất là con người | Bài đăng muộn, ít thời gian để có lượt thích |

## Trước khi nộp

- [x] Thể lệ, điều kiện, mẫu bài
- [x] Bộ gửi trace, thử với Sentry giả lập: 310 span đúng thời gian gốc
- [x] Thí nghiệm 18 phiên: chờ 55 phút nạp lại 14 token, chờ 65 phút nạp lại khoảng 11.700 token, 3/3 lần giống nhau
- [ ] Gửi trace thật vào Sentry và chụp màn hình
- [ ] Điền mọi chỗ `[[...]]`, ảnh Sentry (video đã xong)
- [ ] Founder đọc lại, xác nhận đúng sự thật, đăng trước hạn. Sau khi đăng không nộp bài thứ hai

Bản nháp: [E05-draft.md](E05-draft.md).

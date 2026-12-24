# Quy tắc kinh doanh

| ID | Quy tắc | Thực thi |
|---|---|---|
| BR-01 | Loại cơ hội phạm luật, phạm điều khoản hoặc vượt vốn trước khi chấm điểm | Cột `gate`, `amm rank` |
| BR-02 | Trọng số: lợi nhuận 25, doanh thu sớm 25, nhu cầu 15, tự động hóa 15, mở rộng 10, vốn 10 | Mã + test |
| BR-03 | Không chi vượt tiền hiện có | Mã + test |
| BR-04 | Mọi khoản chi cần phê duyệt (hạn mức tự chi là $0) | Mã + test |
| BR-05 | Tổng chi theo một phê duyệt không vượt hạn mức của nó | Mã + test |
| BR-06 | Giao dịch phải có chứng từ, không ghi trùng | Mã + test |
| BR-07 | Tạo file `governance/KILL_SWITCH` sẽ chặn mọi khoản chi | Mã + test |
| BR-08 | Đề xuất chia lợi nhuận 50/20/30, chỉ khi có lãi và có tiền | Mã + test |
| BR-09 | AI không tự sửa hạn mức hoặc phê duyệt | Quy trình, xem giới hạn bên dưới |
| BR-10 | Không gửi tin hàng loạt; Founder gửi mọi chào hàng | Quy trình |

**Cách duyệt chi:** Founder thêm vào `governance/approvals.json`:
`{"id": "A1", "business": "E01", "max_cents": 300}`

**Giới hạn cần biết:** các kiểm soát này ngăn sai sót, không ngăn được một agent có quyền ghi vào repo. `CODEOWNERS` chỉ có hiệu lực khi bật branch protection. Hàng rào thật là: **AI không giữ thẻ, mật khẩu hay quyền chuyển tiền.** Chuỗi hash phát hiện sửa đổi giữa sổ cái, nhưng không phát hiện việc xóa các dòng cuối hoặc viết lại toàn bộ; lịch sử Git bù một phần.

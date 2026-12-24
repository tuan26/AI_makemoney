# SRS

Trạng thái: **Xong** (có mã và test) · **Thủ công** (AI + Founder làm theo tài liệu) · **Hoãn** (chờ điều kiện trong ROADMAP).

| ID | Chức năng | Trạng thái | Tiêu chí nghiệm thu |
|---|---|---|---|
| FR-001/002 | Nghiên cứu, phát hiện cơ hội | Xong cho Apify | Quét 20.000 Actor, xếp hạng ngách, loại nguồn rủi ro |
| FR-003 | Chấm điểm | Xong | Loại trước, chấm sau; trọng số đúng BR-02 |
| FR-004 | Kế hoạch kinh doanh | Thủ công | Mỗi thử nghiệm có giả thuyết, giá, điều kiện dừng |
| FR-005 | Phân tích đối thủ | Xong cho Apify | `amm probe` trả người dùng hạng 10, 25 và trung vị |
| FR-006 | Tạo sản phẩm | Xong cho E03 | Chạy trên bảng tuyển dụng thật; không tính tiền trùng; giao tiếp phần thiếu ở lần sau |
| FR-007 | Tạo nội dung | Thủ công | Có bản sẵn sàng đăng, không tuyên bố sai |
| FR-008/009 | Quản lý tài khoản, đăng bài | Hoãn | Chỉ qua API chính thức |
| FR-010/011 | Tìm khách, bán hàng | Thủ công | Founder duyệt và gửi từng tin |
| FR-012/013/014 | Đơn hàng, giao hàng, hỗ trợ | Thủ công | Theo quy trình E01/E02 |
| FR-015/016 | Theo dõi thu, chi | Xong | Bắt buộc chứng từ, chống ghi trùng |
| FR-017 | Kiểm soát ngân sách | Xong | BR-03, BR-04, BR-05 |
| FR-018 | Đề xuất tái đầu tư | Xong | BR-08 |
| FR-019 | Dừng mô hình | Xong | Tự chuyển `stopped` hoặc `scale` theo tiền đã nhận |
| FR-020/030 | Tự học, tối ưu | Hoãn | Cần dữ liệu bán hàng thật |
| FR-021 | Tự phát triển | Thủ công | Đề xuất gắn với một thử nghiệm |
| FR-022 | Founder phê duyệt | Xong cho chi tiêu | Chi thiếu phê duyệt bị từ chối |
| FR-023 | Báo cáo | Xong | `reports/LATEST.md` sau mỗi vòng, có 11 KPI |
| FR-024 | Quản lý rủi ro | Thủ công | Bảng rủi ro trong BRD |
| FR-025 | Nhiều mô hình | Xong ở sổ cái | Mỗi giao dịch gắn một mô hình |
| FR-026 | Tìm cuộc thi, bounty | Theo PLAYBOOK | Quét tự động đã thử và bỏ: 30/30 kết quả không dùng được |
| FR-027 | Yêu cầu tài khoản | Xong | `state/accounts.json`, FOUNDER_ACTIONS.md |
| FR-028 | Tự phục hồi | Xong | Tiếp tục từ đĩa; thử lại 3 lần; một nguồn hỏng không dừng cả vòng |
| FR-031 | Hàng đợi và lịch | Xong | Chỉ chạy việc đến hạn, không chạy lặp |
| FR-032 | Theo dõi thử nghiệm | Xong | `state/experiments.json` |
| FR-035 | Báo cáo ngày | Xong | Tách số xác minh, số nền tảng báo và giả định |
| FR-036 | Danh mục đầu tư | Xong | Xếp theo giá trị kỳ vọng |
| FR-037 | Đo quota | Xong | `amm trace` tính token, thời gian chờ, lỗi từ nhật ký phiên; không lưu nội dung |
| FR-033 | Nhật ký kiểm toán | Xong | `state/audit.jsonl` |
| FR-034 | Thông báo | Xong báo cáo; Telegram tùy chọn, chưa thử thật | Chỉ gửi khi danh sách việc thay đổi |
| FR-029 | Chọn model | Hoãn | Chưa dùng API trả phí |

Kiểm thử: `python3 -m unittest`.

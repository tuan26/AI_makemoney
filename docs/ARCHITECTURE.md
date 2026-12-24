# Kiến trúc

```
Founder: tài khoản, KYC, nhận tiền, phê duyệt
   │
Phiên Claude theo lịch: đọc PLAYBOOK, thẩm định, xây, sửa
   │
   ├── amm/        engine: hàng đợi, quét chợ, xét thử nghiệm, KPI, sổ cái
   ├── state/      trạng thái bền vững trong Git
   ├── products/   sản phẩm bán được
   └── governance/ hạn mức, phê duyệt, kill switch
   │
Apify: chạy sản phẩm 24/7, giao hàng, thu tiền
```

## Nền tảng tối thiểu

| Thành phần | Nơi thực hiện |
|---|---|
| Persistent state, task queue | `state/tasks.json`, `amm/state.py`, `amm/engine.py` |
| Scheduler | Phiên Claude theo lịch gọi `python3 -m amm tick` |
| Opportunity database | `state/discover_apify.json`, `business/opportunities/` |
| Experiment tracker | `state/experiments.json` |
| Ledger, budget, approval, kill switch | `amm/core.py`, `governance/` |
| Account registry | `state/accounts.json` |
| Audit log | `state/audit.jsonl` |
| Notification | `reports/LATEST.md`; Telegram nếu có cấu hình |

## Chạy khi không có ai ngồi máy

Ba thứ khác nhau:

- **Subscription (Claude Pro):** quota tương tác và phiên theo lịch. Không kèm API.
- **API:** trả tiền theo lượng dùng, tính riêng. Hiện không dùng.
- **Runtime:** nơi mã chạy. Sản phẩm đã đăng trên Apify không cần Claude.

| Tình huống | Sản phẩm bán hàng | Nghiên cứu và phát triển |
|---|---|---|
| Phiên Claude kết thúc | Vẫn chạy | Tiếp tục ở phiên theo lịch kế tiếp, đọc từ `state/` |
| Máy tính tắt | Vẫn chạy | Vẫn chạy, phiên nằm trên đám mây của Anthropic |
| Hết quota Claude | Vẫn chạy | Dừng tới khi quota mở lại, không mất trạng thái |

### Đã kiểm chứng tới đâu (24/12/2026)

| Điều cần kiểm chứng | Kết quả |
|---|---|
| Tác vụ tự mở phiên mới trên đám mây | **Đã thấy chạy**, kích hoạt thủ công lúc 09:16 UTC |
| Tác vụ theo lịch làm được việc | **Chưa.** Tác vụ chưa có repo nên dừng an toàn; chờ Founder thêm |
| Phiên mới có repo: đọc trạng thái, làm việc, push | **Đạt**, phiên riêng lúc 09:29 UTC, cùng quy trình |
| Phiên sau làm tiếp từ checkpoint | **Đạt**: phiên hai đọc ghi chú của phiên một và hoàn thành việc |
| Gặp việc bị chặn vẫn làm việc khác | **Đạt**: bỏ qua hai việc chờ Founder |
| Không dùng quota trả thêm | `isUsingOverage: false` khi kiểm tra |
| Chạy đúng giờ đã đặt | Chưa thấy; lần đầu 04:34 ngày 25/12 giờ Việt Nam |
| Chạy khi máy tính Founder tắt | Theo [tài liệu](https://code.claude.com/docs/en/routines) là được; chưa thử riêng |
| Hết quota | Theo tài liệu, lượt chạy bị từ chối tới khi quota mở lại. Nếu bật usage credits thì có thể tính thêm tiền |

Hệ thống **chưa** hoạt động liên tục 24/7.

| Phương án chạy engine | Chi phí | Kết luận |
|---|---|---|
| Phiên Claude theo lịch | Trong gói hiện có, dùng chung quota | **Chọn.** Có cả khả năng phán đoán. Chạy dày nhất mỗi giờ một lần [S32] |
| GitHub Actions | Miễn phí | **Loại.** Điều khoản cấm việc không liên quan tới phát triển phần mềm của repo [S33] |
| Cloudflare Workers | Có gói miễn phí, 5 cron | Dự phòng khi cần theo dõi hằng giờ |
| LLM miễn phí (Groq, OpenRouter, Gemini) | $0, hạn mức thấp | Chưa cần: engine và sản phẩm không gọi LLM |
| Model chạy trên máy | Điện, cần phần cứng | Chưa biết cấu hình máy; máy tắt thì dừng |

## Quyết định

| ID | Quyết định | Lý do |
|---|---|---|
| AD-01 | Một model, nhiều vai trò; chưa tạo nhiều agent | Chưa có quy trình nào cần tách |
| AD-02 | Engine chỉ dùng thư viện chuẩn | $0, ít hỏng |
| AD-03 | Trạng thái là JSON trong Git | Sống qua mọi phiên, xem được lịch sử |
| AD-04 | Engine không thể tiêu tiền, đăng bài hay nhắn khách | Các việc đó cần Founder |
| AD-05 | Bỏ quét HN và bounty tự động | Chạy thử 120 kết quả, gần như không có kết quả dùng được |
| AD-06 | Sản phẩm chỉ dùng API công khai, không đăng nhập, không proxy | Giảm rủi ro điều khoản và chi phí chạy |
| AD-07 | Bỏ Ashby (24/12/2026) | Tài liệu và điều khoản không có câu nào cho bên thứ ba dùng lại |
| AD-08 | Mỗi ngày một phiên mới, đọc trạng thái từ Git | Không mang theo ngữ cảnh cũ nên ít tốn quota |
| AD-09 | Không chờ phê duyệt trong phiên | Một lần chờ 4 giờ 35 phút khiến phiên phải nạp lại 262.183 token |
| AD-10 | Tải dữ liệu dạng nén | Giảm khoảng 3 đến 18 lần dung lượng phải trả tiền |

Quay lui: mỗi thay đổi là một commit; dùng `git revert`.

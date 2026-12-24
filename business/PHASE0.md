# Phase 0: Nghiên cứu cơ hội (24/12/2026)

## Kết luận sau vòng đánh giá lại

Đã xét 46 cơ hội, với bộ lọc mới: mô hình cần Founder bán hoặc giao hàng thường xuyên thì tạm dừng.

| Thử nghiệm | Trạng thái | Lý do |
|---|---|---|
| [E03](experiments/E03-hiring-monitor.md) Company Hiring Monitor | **Chờ tài khoản** | Bán nhiều lần, chạy và thu tiền không cần Founder |
| E04 Actor thứ hai | Đang nghiên cứu | Chọn từ dữ liệu quét chợ hằng tuần |
| [E01](experiments/E01-app-audit.md) Kiểm tra bảo mật app | Tạm dừng | Cần Founder giao tiếp từng đơn. Nếu mở lại, chỉ bán gói báo cáo; không bán sửa lỗi |
| [E02](experiments/E02-local-website.md) Website cửa hàng VN | Tạm dừng | Cần Founder bán hàng. Cách tiếp cận hợp lệ duy nhất đã xét là khách tự tìm đến; chào hàng hàng loạt cần đồng ý trước |

Danh sách: [opportunities.csv](opportunities/opportunities.csv), `python3 -m amm rank`.

## Dữ liệu thật từ Apify Store (24/12/2026)

- 142.475 Actor. Hạng 1.000 có 86 người dùng/30 ngày; hạng 5.000 còn 5 [S26].
- Apify nói trả nhà phát triển khoảng $1,4–2 triệu mỗi tháng; con số chưa được kiểm toán [S35]. Phần lớn chảy về số ít sản phẩm.
- Người bán tự công bố: $466 trong khoảng 3 tháng, 64% đến từ một sản phẩm [S36].
- Dữ liệu mở hợp lệ có rất ít người dùng: FDA, World Bank, OpenAlex, GitHub, npm đều có trung vị 1 người dùng/30 ngày. Cầu lớn nằm ở việc cào trang thương mại, loại ta tránh vì điều khoản. **Chưa có ứng viên E04 đạt chuẩn.**
- Bị loại nhờ đo trước: hóa đơn điện tử EU, gói thầu chính phủ, quét Supabase, sitemap, SEC, bằng sáng chế.

## Những điều làm thay đổi kế hoạch ban đầu

1. **Template $9 không phải đường nhanh tới tiền.** Gumroad yêu cầu tối thiểu $100 mới rút được [S12]. Sau phí khoảng 10% + $0,50 và phí thẻ 2,9% + $0,30, mỗi đơn còn khoảng $7, tức cần khoảng 15 đơn.
2. **Chatbot cho cửa hàng nhỏ khó bán hơn dự kiến.** Meta có trợ lý bán hàng miễn phí trên fanpage; gói của bên bán phần mềm từ 500.000 đồng [S8].
3. **Sổ sách hộ kinh doanh có nhu cầu lớn nhưng không có giá.** Hạn thông báo doanh thu 31/01/2027 là thật [S15], song mẫu Excel và nhiều phần mềm đang được phát miễn phí [S14].
4. **YouTube/TikTok tự động không hợp với giai đoạn đầu.** YouTube tắt kiếm tiền với nội dung hàng loạt [S18]; TikTok cần khoảng 1.000 follower [S17].
5. **Không được tự động hóa khâu gửi chào hàng.** Fiverr cấm bot nhắn hàng loạt và tin nhắn quảng cáo [S23]. Phần tự động hóa phải nằm ở khâu giao hàng.
6. **Claude Pro giá $20/tháng** nếu trả theo tháng [S24], gấp đôi vốn. Không mua thêm API ở giai đoạn này.

## Độ tin cậy

- **B:** có nguồn từ tìm kiếm, phần lớn đọc qua đoạn trích. Môi trường này chặn mở trực tiếp hầu hết trang nguồn. Các nguồn đọc trực tiếp: [S24], [S26], [S32], [S33], [S34].
- **C:** nhận định của AI, chưa có dữ liệu.
- **A:** đo trực tiếp từ dữ liệu gốc. Đo được người dùng của đối thủ không có nghĩa là họ sẽ mua của ta. **Chưa mô hình nào có khách trả tiền.**

Điểm thành phần 1–10 là đánh giá của AI. Chênh lệch vài điểm giữa hai cơ hội không có ý nghĩa thống kê.

Điều cần xác minh tại nguồn trước khi phụ thuộc vào: điều kiện rút tiền Fiverr tại VN, quyền tham gia hackathon từ VN, chính sách Apify.

## Nguồn

- S1: [Upwork Research](https://www.upwork.com/research/ai-generated-work-is-creating-more-work-for-humans), [Search Engine Journal](https://searchenginejournal.com/ai-slop-cleanup-job-listings-report/588235)
- S2: [Valletta Software](https://vallettasoftware.com/vibe-coding-cleanup/supabase-security-audit)
- S3: [Contra](https://contra.com/s/EAOmEkoU-vibe-coded-app-pen-test-find-critical-flaws-in-48-hours)
- S4: [Upwork catalog](https://www.upwork.com/services/product/development-it-a-complete-security-and-code-audit-of-your-lovable-bolt-or-cursor-app-2057172348364520481)
- S5: [Supabase changelog 45329](https://supabase.com/changelog/45329)
- S6: [Sapo: chi phí thiết kế website](https://www.sapo.vn/blog/chi-phi-thiet-ke-website)
- S7: [ProZ](https://www.proz.com/profile/3107053), [VideoDubber](https://videodubber.ai/translate-english-subtitles-to-vietnamese/)
- S8: [Brands Vietnam: Meta Business AI](https://www.brandsvietnam.com/congdong/topic/tong-quan-ve-tro-ly-ban-hang-meta-business-ai-tren-facebook-messenger-moi-nhat-2026), [MISA](https://amis.misa.vn/301351/phan-mem-chat-da-kenh-tu-dong/)
- S9: [Twilio hackathon](https://twilio.devpost.com/)
- S10: [Nebius](https://nebiusglobalaihackathon.devpost.com/), [QNX](https://qnx.devpost.com/), [Cognizant](https://cognizant-agenticweb.devpost.com/)
- S11: [Apify](https://docs.apify.com/platform/actors/publishing/monetize)
- S12: [Gumroad: getting paid](https://gumroad.com/help/article/13-getting-paid), [phí](https://checkoutpage.com/blog/gumroad-fees), [mức rút tối thiểu](https://getpaidatlas.com/guides/gumroad-payout-countries)
- S13: [DEV: bán template Notion](https://dev.to/fermainpariz/how-to-make-money-selling-notion-templates-in-2026-realistic-guide-5g09)
- S14: [MISA mẫu sổ](https://amis.misa.vn/63972/mau-so-sach-ke-toan-ho-kinh-doanh-excel/), [KiotViet miễn phí](https://vcci.com.vn/tin-tuc/kiotviet-mien-phi-phan-mem-ke-toan-cho-ho-kinh-doanh)
- S15: [Báo Pháp Luật](https://baophapluat.vn/mien-thue-gtgt-va-tncn-cho-ho-kinh-doanh-doanh-thu-tu-1-ty-dong-tro-xuong-thong-bao-doanh-thu-trong-thang-1-2027.html)
- S16: [Shopify](https://shopify.dev/docs/apps/launch/distribution/revenue-share)
- S17: [Shopee](https://shopee.vn/blog/tiep-thi-lien-ket-shopee-la-gi/), [Viettel Store: TikTok Affiliate](https://viettelstore.vn/tin-tuc/tiktok-affiliate-la-gi-cach-hoat-dong-kiem-tien-tu-a-z-2026)
- S18: [TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)
- S19: [DesignRush](https://news.designrush.com/ai-overviews-publisher-traffic-website-strategy-2026), [Neowin](https://www.neowin.net/news/report-ai-overviews-are-crushing-small-publishers-as-google-search-traffic-drops-60)
- S20: [DEV: phân tích bounty](https://dev.to/zeroknowledge0x/i-analyzed-1000-github-bounty-issues-heres-what-actually-pays-and-whats-a-waste-of-time-geb)
- S21: [The Register](https://www.theregister.com/2026/02/18/hackerone_ai_policy/), [Bugcrowd](https://www.bugcrowd.com/blog/bugcrowd-policy-changes-to-address-ai-slop-submissions/)
- S22: [Etsy fees](https://etsy.com/legal/fees)
- S23: [Fiverr Community Standards](https://help.fiverr.com/hc/en-us/articles/32242973123985), [Upwork bots](https://support.upwork.com/hc/en-us/articles/43342677368467-Use-bots-and-other-automation-properly)
- S24: [Claude pricing](https://claude.com/pricing)
- S25: [Fiverr fees](https://vaultleap.com/blog/fiverr-fees-explained-2026), [AI trên Fiverr](https://help.fiverr.com/hc/en-us/articles/37333301560593)
- S26: [Apify Store API](https://api.apify.com/v2/store), đo 24/12/2026
- S27: [E-Invoice Validator](https://apify.com/eleqant/e-invoice-validator-parser), [Parser](https://apify.com/fast_data_asap/xrechnung-zugferd-einvoice-parser)
- S28: [Supabase RLS Scanner](https://apify.com/renzomacar/supabase-rls-scanner), [Pre-Launch Audit](https://apify.com/pricegate/pricegate-7.md)
- S29: [RapidAPI payouts](https://docs.rapidapi.com/docs/payouts-and-finance), [Trustpilot](https://ca.trustpilot.com/review/rapidapi.com)
- S30: [x402 và MCP](https://eseospace.com/blog/mcp-payments-x402-and-stripe/)
- S31: [Apify Affiliate](https://apify.com/partners/affiliate)
- S32: [Claude Code scheduled tasks](https://code.claude.com/docs/en/routines)
- S33: [Điều khoản GitHub Actions](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features)
- S34: [Điều khoản đăng bán Apify](https://docs.apify.com/legal/store-publishing-terms-and-conditions), [lịch trả tiền](https://docs.apify.com/actors/monetize/monthly-payouts)
- S35: [Phân tích số liệu trả tiền của Apify](https://explainx.ai/blog/apify-2-million-creator-payouts-agents-pay-for-tools-x402-claimed-vs-verified-december-2026)
- S36: [Ba tháng bán Actor, số liệu thật](https://dev.to/fade97/three-months-of-selling-scrapers-on-the-apify-store-with-the-real-numbers-5fd0)

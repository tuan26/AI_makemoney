# Bộ vector chủ đề Việt Nam cho Adobe Stock

11 hình SVG, chưa đăng ở đâu. Xem nhanh: [contact-sheet.jpg](contact-sheet.jpg).

- `svg/`: file nộp. 10 hình 4800×3600 (17,3 MP), một họa tiết lặp liền mạch 4800×4800 (23 MP).
- `metadata.json`: tiêu đề và từ khóa tiếng Anh, từ quan trọng đứng trước.
- `src/`: mã vẽ. Dựng lại: `python3 src/build.py [tên hình]`.

Hình không có chữ, font, ảnh bitmap, logo, người thật. Hai nông dân trong `terraces` là nhân vật hư cấu, nhỏ, không có nét mặt.

## Điều kiện Adobe Stock

**Chưa đọc được trang gốc nào.** Ngày 24/12/2026 Founder đã cho phép helpx.adobe.com, nhưng máy chủ Adobe từ chối truy cập tự động (lỗi 403, thử 9 trang). Founder cần tự mở bằng trình duyệt; đừng thử lại bằng AI. Các dòng dưới lấy từ bản tóm tắt của công cụ tìm kiếm, chỉ giới hạn ở trang Adobe.

| Điều kiện (theo bản tóm tắt) | Bộ này | Trang cần mở lại |
|---|---|---|
| Nhận SVG, AI, EPS; không nhận ZIP hay JPEG thay vector | SVG | [vector](https://helpx.adobe.com/stock/contributor/help/vector-requirements.html) |
| Artboard 15–65 MP, bắt đầu ở (0,0), RGB, tối đa 45 MB | Đạt, có test | như trên |
| Nội dung AI phải tích "Created using generative AI tools"; vector AI được nhận, nộp ở loại "Vectors" | Tích cho cả 11 hình | [nộp nội dung AI](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/submit-generative-ai-content.html), [FAQ](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/adobe-stock-generative-ai-faq.html) |
| Vector AI phải được chỉnh để dễ sửa như vector thường | Hình khối, nhóm riêng; chưa mở thử bằng Illustrator | [vector AI](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-vector-submission-guidelines.html) |
| Tiêu đề nên tối đa 70 ký tự, tối đa 49 từ khóa, 10 từ đầu quan trọng nhất | Đạt, có test | [tiêu đề, từ khóa](https://helpx.adobe.com/stock/contributor/content-policies-guidelines/metadata/tips-effective-titles-keywords.html) |

**Hình vẽ bằng mã do AI viết có phải gắn nhãn AI không?** Chưa thấy trang nào nói riêng về trường hợp này. Bản tóm tắt FAQ mô tả AI tạo sinh là công cụ tạo nội dung từ lời nhắc bằng máy học, nên trường hợp này nhiều khả năng thuộc diện phải gắn. Quyết định: luôn gắn nhãn.

**Chưa xác minh:** ô "People and Property are fictional" có cần cho `terraces` không; giới hạn tải lên của tài khoản mới; mức rút $25 và thời hạn 45 ngày; Việt Nam có nhận tiền được không; mẫu thuế; hình đã công khai trên GitHub có ảnh hưởng gì không.

## Cách nộp

1. Mở lại các trang trên và đối chiếu bảng.
2. Mở thử một SVG bằng Illustrator hoặc Inkscape nếu có.
3. Nộp trước 3 hình: `pho`, `bicycle`, `halong`. Nếu bị từ chối, sửa theo lý do rồi mới nộp tiếp.
4. Dán tiêu đề và từ khóa, tích nhãn AI.

Dừng theo tiêu chí ở [CHANNELS.md](../../business/CHANNELS.md): 50 hình được duyệt, 90 ngày, dưới 5 lượt mua.

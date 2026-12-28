# Bài tập về nhà: Thiết kế quy trình xử lý phản đối 'Bán trên sàn thương mại điện tử chi phí cao quá, không có lãi' cho Shopee Mall

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S11_L01_BTVN_VDNC_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 11 - Kỹ năng xử lý từ chối
- **Lesson:** Lesson 2: Các mô hình xử lý từ chối khách hàng
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Trung bình
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Shopee Mall tiếp cận thuyết phục một thương hiệu thời trang công sở có chuỗi 15 cửa hàng vật lý mở gian hàng chính hãng trên sàn.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Phát triển và Quản trị Tài khoản Thương hiệu Cao cấp

Giám đốc Tài chính của thương hiệu thời trang kiên quyết từ chối hợp tác: 'Bên anh tính rồi, bán trên Shopee Mall mất đủ thứ phí: Phí cố định 8%, phí dịch vụ freeship 6%, phí thanh toán 3%, voucher khuyến mãi nữa thì mất toi 20-25% doanh thu! Biên lợi nhuận ngành thời trang làm sao chịu nổi, bán thế này chỉ béo sàn chứ thương hiệu lỗ sấp mặt! Bên anh cứ bán tại cửa hàng vật lý với chạy Facebook tự chốt đơn ăn trọn 100% doanh thu cho lành'. Bạn cần thiết kế quy trình xử lý phản đối chi phí sàn bằng việc phân tích bài toán Tổng chi phí bán hàng (Total Cost of Sales) giữa cửa hàng truyền thống, quảng cáo Facebook và sàn Shopee.

## 4. Dữ liệu / Thông tin đầu vào
| Các kênh bán lẻ so sánh | Chi phí cấu thành trên doanh thu | Lợi thế cạnh tranh | Rủi ro tiềm ẩn lớn nhất |
| :--- | :--- | :--- | :--- |
| **Cửa hàng vật lý (Showroom)** | Chi phí mặt bằng (15%), Nhân viên (10%), Điện lạnh (5%) = 30% | Khách thử đồ trực tiếp, thương hiệu uy tín | Bị giới hạn bán kính phục vụ 3km, chi phí mặt bằng chết hàng tháng |
| **Chạy quảng cáo Facebook tự chốt**| Chi phí chạy Ads (25-35%), Lương trực page (8%), Hoàn hàng (10%) = 45-50% | Tiếp cận nhanh theo chiến dịch | Chi phí quảng cáo Facebook ngày càng đắt đỏ, tài khoản hay bị khóa |
| **Gian hàng Shopee Mall** | Phí sàn tổng hợp (15-18%) chỉ trả KHI CÓ ĐƠN HÀNG THÀNH CÔNG | Tiếp cận 40 triệu người mua sắm có sẵn, sàn lo hạ tầng và thanh toán | Cạnh tranh về hiển thị và phụ thuộc thuật toán sàn |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Phân tích bóc tách các 'Chi phí Ẩn' khổng lồ của kênh cửa hàng vật lý và Facebook
Chỉ ra vì sao bán hàng truyền thống tốn tới 30% chi phí cố định dù có bán được hàng hay không, và quảng cáo Facebook tốn 30-40% tiền chạy Ads mà không bảo đảm ra đơn.

### Nhiệm vụ 2: Thiết kế Bài toán 'Phí trên Thành công' (Cost-per-Acquisition - CPA)
Chứng minh rằng phí Shopee 15-18% chỉ phát sinh khi giao hàng thành công và tiền đã về tài khoản, không phải trả trước một đồng chi phí mặt bằng nào.

### Nhiệm vụ 3: Thiết kế Chiến lược Định giá Riêng biệt cho Kênh Sàn (Channel-specific Pricing)
Hướng dẫn thương hiệu phát triển dòng sản phẩm độc quyền cho kênh online với cấu trúc giá tối ưu để bảo đảm biên lợi nhuận ròng trên 25%.

### Nhiệm vụ 4: Soạn thảo kịch bản đối thoại đàm phán bảo vệ mô hình kinh tế sàn với Giám đốc Tài chính
Lời đối thoại phân tích bài toán mở rộng thị trường ra 34 tỉnh thành mà không cần phải đầu tư hàng tỷ đồng mở thêm 50 cửa hàng vật lý.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Bảng đối chiếu cấu trúc Tổng Chi phí Bán hàng (Total Cost of Sales) 3 kênh phân phối.
- Phần 2: Phân tích cơ chế tài chính an toàn của mô hình Phí trên Đơn hàng thành công (CPA).
- Phần 3: Chiến lược cấu trúc danh mục sản phẩm và giá độc quyền kênh sàn (E-commerce SKUs).
- Phần 4: Kịch bản đàm phán thuyết phục Giám đốc Tài chính bằng số liệu kinh tế định lượng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Tư duy phân tích tài chính bán lẻ đa kênh uyên thâm (3.5 điểm)
- Bóc tách đầy đủ các chi phí cố định (mặt bằng, điện nước, nhân sự) của bán lẻ truyền thống (2.0 điểm).
- Chỉ ra rủi ro chi phí quảng cáo Facebook Ads tăng vọt làm ăn mòn lợi nhuận tự chốt đơn (1.5 điểm).

2. Tiêu chí 2: Lập luận mô hình phí biến đổi (Variable Cost) sắc bén (3.5 điểm)
- Chứng minh ưu thế vượt trội: Không bán được hàng thì không mất phí sàn (2.0 điểm).
- Mô hình phát triển sản phẩm riêng cho sàn giúp bảo vệ hệ thống giá của showroom vật lý (1.5 điểm).

3. Tiêu chí 3: Bản lĩnh đàm phán số liệu với lãnh đạo tài chính (3.0 điểm)
- Ngôn phong tài chính chính xác, sử dụng đúng các thuật ngữ CPA, Net Margin, TCO, Chi phí bán hàng (1.5 điểm).
- Thuyết phục thành công thương hiệu mở gian hàng chính hãng Shopee Mall mở rộng quy mô toàn quốc (1.5 điểm).

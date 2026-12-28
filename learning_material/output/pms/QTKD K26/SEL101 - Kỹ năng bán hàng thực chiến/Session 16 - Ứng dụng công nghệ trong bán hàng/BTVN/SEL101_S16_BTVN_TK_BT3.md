# Bài tập về nhà: Thiết kế Bảng điều khiển Quản trị Bán hàng Thời gian thực Sales Dashboard cho Bách Hóa Xanh

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S16_L01_BTVN_TK_BT3
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 16 - Ứng dụng công nghệ trong bán hàng
- **Lesson:** Lesson 3: Quản lý số liệu & báo cáo bán hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Bách Hóa Xanh vận hành chuỗi hơn 1.700 siêu thị mini chuyên bán thực phẩm tươi sống và hàng tiêu dùng nhanh (FMCG).

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Phân tích Dữ liệu Bán lẻ & Báo cáo Quản trị (Head of Retail BI & Analytics)

Tại chuỗi bán lẻ thực phẩm tươi sống (thịt, cá, rau củ), tốc độ tiêu thụ hàng hóa và tỷ lệ hao hụt hàng ngày quyết định sự sống còn của doanh nghiệp. Nếu cuối ngày mới biết số lượng rau tồn bị hỏng thì cửa hàng đã chịu lỗ; nếu để quầy thịt hết hàng vào giờ cao điểm chiều (17h - 19h) thì khách hàng sẽ bỏ sang chợ truyền thống. Do đó, việc theo dõi dữ liệu không thể làm thủ công qua bảng tính Excel gửi theo ngày. Bạn hãy thiết kế Bảng điều khiển Quản trị Bán hàng Thời gian thực (Executive Real-time Sales Dashboard) dành riêng cho Ban Giám đốc và các Cửa hàng trưởng Bách Hóa Xanh.

## 4. Dữ liệu / Thông tin đầu vào
| Khối dữ liệu trên Dashboard | Chỉ số đo lường chính (KPIs) | Tần suất cập nhật dữ liệu | Ngưỡng cảnh báo tự động |
| :--- | :--- | :--- | :--- |
| **Khối 1: Tốc độ Doanh thu & Nhịp mua** | Doanh thu tích lũy trong ngày, Số hóa đơn, Giá trị giỏ hàng trung bình (AOV) | Cập nhật mỗi 15 phút từ hệ thống POS | Cảnh báo Đỏ nếu doanh thu tích lũy đạt dưới 80% chỉ tiêu cùng giờ tuần trước |
| **Khối 2: Tươi sống & Cân đối Hao hụt** | Tỷ lệ hàng tươi hủy bỏ (Wastage Rate), Tốc độ xả hàng giảm giá sau 16h | Cập nhật mỗi 30 phút theo lệnh quét mã vạch | Cảnh báo Vàng nếu tỷ lệ rau củ tồn quá 25% tồn đầu ngày vào lúc 16h00 |
| **Khối 3: Hiệu suất Hàng Bán chạy (Hot Items)** | Top 20 mặt hàng doanh số cao nhất, Tỷ lệ hết hàng tại quầy (Out-of-Stock - OOS) | Cập nhật thời gian thực tức thì | Cảnh báo Đỏ nhấp nháy nếu các mặt hàng thịt heo, trứng gà hết hàng trước 18h |
| **Khối 4: Hiệu quả Nhân sự & Tốc độ Thanh toán** | Thời gian quét mã tính tiền trung bình/khách, Số lượt khách xếp hàng chờ > 3 người | Cập nhật mỗi 5 phút qua camera AI quầy thu ngân | Cảnh báo chuông reo yêu cầu mở thêm quầy thu ngân phụ |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế bố cục trực quan hóa (Visual Layout) cho Bảng điều khiển Dashboard
Mô tả nguyên lý thị giác: Vị trí đặt biểu đồ doanh thu tổng, bản đồ nhiệt (Heatmap) cửa hàng, đồng hồ đo tốc độ thanh toán và bảng danh sách cảnh báo khẩn cấp.

### Nhiệm vụ 2: Thiết lập cơ chế Kích hoạt Hành động Tự động (Action-triggering Rules)
Mô tả hành động của hệ thống khi có cảnh báo: Tự động in tem giảm giá 30% cho lô rau muống vào lúc 16h30; tự động gửi tin nhắn điều xe giao bổ sung trứng gà từ kho trung tâm.

### Nhiệm vụ 3: Quy định cơ chế phân cấp quyền xem báo cáo (Role-based Dashboard Views)
Tách bạch giao diện: Giao diện chi tiết từng mã hàng cho Cửa hàng trưởng; Giao diện tổng hợp chỉ số kinh doanh so sánh giữa các tỉnh cho Ban Tổng Giám đốc.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Tôn chỉ thiết kế và công nghệ nền tảng của Bảng điều khiển Sales Dashboard thời gian thực.
- Phần 2: Cấu trúc 4 khối dữ liệu trọng yếu, sơ đồ thị giác và quy tắc kích hoạt cảnh báo thông minh.
- Phần 3: Cơ chế phân quyền hiển thị và quy trình phối hợp xử lý số liệu giữa cửa hàng và kho vận.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Thiết kế giao diện Dashboard khoa học, trực quan, chuyên nghiệp (5.0 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Bố cục thông tin tuân thủ nguyên lý trực quan hóa dữ liệu (Data Visualization Best Practices) (2.5 điểm).
- Bao quát đầy đủ các chỉ số sống còn của ngành bán lẻ FMCG tươi sống (Doanh thu, Hao hụt, Hết hàng, Xếp hàng) (2.5 điểm).

2. Tiêu chí 2: Khả năng tự động hóa kích hoạt hành động nghiệp vụ (5.0 điểm)
- Biến dữ liệu từ trạng thái báo cáo thụ động thành hành động giải cứu doanh số và xả hàng tồn tức thời (2.5 điểm).
- Cơ chế phân quyền hợp lý, giúp từng cấp quản trị nắm bắt đúng thông tin cần thiết để ra quyết định nhanh (2.5 điểm).

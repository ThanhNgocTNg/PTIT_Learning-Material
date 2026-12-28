# Bài tập về nhà: Phân tích chiến lược tiếp cận chuỗi nhà thuốc bán lẻ chào gói Combo Viễn thông Viettel

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S06_L01_BTVN_PT_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 06 - Thực hành
- **Lesson:** Lesson 1: Thực hành tiếp cận và giao tiếp với khách hàng
- **Mức độ:** Mức 3: Phân tích (PT) - Khá
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Viettel cung cấp gói giải pháp viễn thông số toàn diện cho chuỗi bán lẻ dược phẩm: Internet cáp quang dự phòng 2 đường truyền, Tổng đài chăm sóc khách hàng 1800, và Hóa đơn điện tử kết nối cổng Dược Quốc gia.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Tư vấn Khách hàng Chuỗi Bán lẻ (Retail Chain Account Executive)

Các chuỗi nhà thuốc hiện đại (như Long Châu, An Khang, Pharmacity) phụ thuộc 100% vào đường truyền Internet để tra cứu đơn thuốc điện tử và đồng bộ dữ liệu về Bộ Y tế. Nếu mạng rớt 10 phút, nhà thuốc không thể bán được thuốc theo đơn. Bạn cần phân tích phương pháp tìm kiếm thông tin mở rộng điểm bán mới của chuỗi và xây dựng chiến lược tiếp cận Giám đốc Vận hành chuỗi.

## 4. Dữ liệu / Thông tin đầu vào
| Nhu cầu vận hành nhà thuốc | Hậu quả khi mất mạng viễn thông | Giải pháp Viettel Telecom tích hợp |
| :--- | :--- | :--- |
| **Tra cứu cổng Dược Quốc gia** | Bị cơ quan quản lý phạt vi phạm, khách phải chờ đợi | Đường truyền Internet quang kép (1 line quang + 1 line 4G Failover tự động) |
| **Thanh toán QR & Thẻ ngân hàng** | Khách bỏ đi không mua thuốc vì không có tiền mặt | Đường truyền ưu tiên băng thông POS không độ trễ |
| **Gọi điện hỏi dược sĩ chuyên môn**| Cuộc gọi bị gián đoạn, mất dữ liệu ghi âm tư vấn | Tổng đài ảo Cloud IP Phone quản lý tập trung toàn quốc |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Phân tích 3 nguồn tìm kiếm thông tin mở rộng mặt bằng mới của chuỗi nhà thuốc
Chỉ ra cách săn tin từ giấy phép mở địa điểm kinh doanh của Sở Y tế và tin tuyển dụng dược sĩ bán hàng.

### Nhiệm vụ 2: Đánh giá mức độ tổn thất kinh tế khi rớt mạng viễn thông tại chuỗi
Tính toán thiệt hại doanh thu và uy tín trong 1 giờ mất kết nối tại 500 nhà thuốc.

### Nhiệm vụ 3: Thiết kế giải pháp dự phòng không gián đoạn (Zero-Downtime Guarantee)
Xây dựng cơ chế chuyển mạch tự động 4G trong vòng 3 giây bảo đảm hệ thống vận hành liên tục.

### Nhiệm vụ 4: Soạn kịch bản tiếp cận Giám đốc Vận hành chuỗi nhà thuốc
Viết lời đối thoại đi thẳng vào bài toán bảo hiểm đường truyền và cam kết bảo hành kỹ thuật trong 60 phút.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Phân tích nguồn săn tin tức thời điểm mở nhà thuốc mới.
- Phần 2: Bảng định lượng tổn thất kinh tế khi gián đoạn mạng.
- Phần 3: Giải pháp công nghệ chuyển mạch tự động Failover.
- Phần 4: Kịch bản đối thoại tiếp cận Giám đốc Vận hành sắc bén.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Phân tích thông tin thị trường và nguồn săn tin nhạy bén (3.0 điểm)
- Khai thác đúng các kênh cấp phép hành nghề y dược và tuyển dụng địa bàn (1.5 điểm).
- Nắm bắt được tốc độ mở chuỗi thần tốc của ngành dược phẩm hiện nay (1.5 điểm).

2. Tiêu chí 2: Lập luận rủi ro kinh tế và giải pháp kỹ thuật thuyết phục (3.5 điểm)
- Công thức tính thiệt hại tài chính: `Tổn thất = Số điểm bán * Doanh thu trung bình/giờ * Tỷ lệ hủy đơn` (2.0 điểm).
- Giải pháp chuyển mạch tự động qua sóng 4G Viettel xóa bỏ hoàn toàn nỗi lo rớt mạng (1.5 điểm).

3. Tiêu chí 3: Kịch bản tiếp cận cấp cao chuyên nghiệp (3.5 điểm)
- Phong thái chuyên gia đối tác hạ tầng chiến lược, không phải người bán mạng dân dụng (2.0 điểm).
- Cam kết SLA bảo dưỡng kỹ thuật tận nơi trong 60 phút tạo sự an tâm vượt trội (1.5 điểm).

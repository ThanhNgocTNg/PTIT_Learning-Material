# Bài tập về nhà: Tự động hóa quy trình nuôi dưỡng khách hàng tiềm năng Lead Nurturing trên CRM VNPAY

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S16_L01_BTVN_VDNC_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 16 - Ứng dụng công nghệ trong bán hàng
- **Lesson:** Lesson 1: CRM & quản lý khách hàng
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Trung bình
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
VNPAY cung cấp giải pháp cổng thanh toán VNPAY-QR và máy thanh toán thẻ SmartPOS cho hàng trăm ngàn điểm bán lẻ.

## 3. Tình huống
**Vai trò của sinh viên:** Trưởng nhóm Tự động hóa Tiếp thị & CRM (Marketing Automation & CRM Lead)

Mỗi tháng có hơn 5.000 chủ cửa hàng bán lẻ (chủ quán cà phê, tiệm tạp hóa, thời trang) đăng ký tìm hiểu giải pháp lắp đặt VNPAY-QR trên website. Tuy nhiên, đội ngũ bán hàng chỉ có 20 nhân sự, không thể gọi điện tư vấn kịp thời cho toàn bộ 5.000 đầu mối. Kết quả là hơn 70% khách hàng sau 3 ngày không được chăm sóc đã chuyển sang sử dụng mã QR của ngân hàng thương mại hoặc đối thủ cạnh tranh. Bạn được giao trọng trách thiết kế Chuỗi Tự động hóa Nuôi dưỡng Khách hàng Tiềm năng (Automated Lead Nurturing Workflow) đa kênh (Zalo ZNS, Email, SMS, Cuộc gọi AI) kích hoạt theo hành vi thực tế của khách hàng trong 14 ngày.

## 4. Dữ liệu / Thông tin đầu vào
| Ngày kích hoạt | Kênh tương tác tự động | Nội dung thông điệp nuôi dưỡng | Hành vi kích hoạt rẽ nhánh (Condition Branch) |
| :--- | :--- | :--- | :--- |
| **Phút thứ 5 sau đăng ký** | Zalo OA / ZNS | Thư chào mừng tự động kèm link tải tài liệu 'Bí quyết tăng 30% doanh thu nhờ thanh toán VNPAY-QR' | - Nếu bấm xem tài liệu: +15 điểm Lead<br>- Nếu không mở: Gửi lại tin nhắn nhắc sau 24h |
| **Ngày thứ 3** | Email doanh nghiệp | Video ngắn 2 phút: Hướng dẫn chủ quán tải ứng dụng quản lý doanh thu VNPAY Merchant 1 chạm | - Nếu xem hết video: Tự động giao cho Sales gọi điện tư vấn máy SmartPOS<br>- Nếu chưa xem: Tiếp tục chuỗi email chia sẻ kinh nghiệm |
| **Ngày thứ 7** | Zalo ZNS ưu đãi độc quyền | Thông báo: 'Tài trợ miễn phí biển bảng VNPAY-QR trưng bày tại quầy trị giá 300k cho khách hoàn tất thủ tục tuần này' | - Nếu bấm 'Đăng ký nhận quà': Kích hoạt tạo hợp đồng điện tử e-Contract ký ngay |
| **Ngày thứ 14** | Cuộc gọi Trợ lý Ảo AI (Voicebot) | Trợ lý ảo AI gọi điện khảo sát: 'Chào anh/chị, anh/chị đã mở xong mã thanh toán QR chưa, em có thể hỗ trợ gì thêm?' | Ghi nhận phản hồi và chuyển tiếp dữ liệu về CRM |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế sơ đồ luồng tự động hóa nuôi dưỡng (Automation Workflow Diagram)
Mô tả logic điều kiện rẽ nhánh (If/Else) dựa trên hành vi mở tin nhắn, nhấp liên kết và xem video.

### Nhiệm vụ 2: Xây dựng ma trận nội dung tạo giá trị qua 4 điểm chạm
Soạn thảo thông điệp giải tỏa nỗi lo của chủ tiệm nhỏ về: Phí giao dịch, tính minh bạch đối soát tiền về tài khoản và hỗ trợ kỹ thuật.

### Nhiệm vụ 3: Tính toán hiệu quả kinh tế và mức độ tiết kiệm nguồn lực
Giả định tỷ lệ chuyển đổi tăng từ 5% lên 18% trên 5.000 lead/tháng. Tính số lượng điểm bán mới gia tăng và số giờ công lao động tiết kiệm được cho đội ngũ Sales.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Khung kiến trúc luồng Tự động hóa Nuôi dưỡng Lead Nurturing tại VNPAY.
- Phần 2: Chi tiết nội dung 4 điểm chạm đa kênh và cơ chế chấm điểm hành vi.
- Phần 3: Bảng tính toán bài toán tài chính, hiệu quả chuyển đổi và ROI đầu tư phần mềm CRM.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Thiết kế luồng tự động hóa thông minh, logic mạch lạc (5.0 điểm)
- Sơ đồ luồng rẽ nhánh điều kiện (If/Else) rõ ràng, tận dụng sức mạnh đa kênh Zalo, Email, Voicebot (2.5 điểm).
- Nội dung chăm sóc nuôi dưỡng mang lại kiến thức giá trị thật sự cho chủ quán (2.5 điểm).

2. Tiêu chí 2: Tính toán hiệu quả định lượng và tính khả thi công nghệ (5.0 điểm)
- Tích hợp mượt mà dữ liệu giữa hệ sinh thái Marketing Automation và hệ thống Core CRM (2.5 điểm).
- Tính đúng: Số điểm bán mới tăng thêm = 5.000 * (18% - 5%) = 650 điểm bán mới mỗi tháng; giải phóng hàng trăm giờ gọi điện thủ công (2.5 điểm).

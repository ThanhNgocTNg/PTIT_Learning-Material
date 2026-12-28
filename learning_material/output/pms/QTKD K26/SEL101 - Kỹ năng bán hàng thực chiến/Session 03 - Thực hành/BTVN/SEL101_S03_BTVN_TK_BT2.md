# Bài tập về nhà: Thiết kế hệ sinh thái giải pháp thấu hiểu và phục hồi khách hàng rời bỏ dịch vụ Ví điện tử MoMo

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S03_L01_BTVN_TK_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 03 - Thực hành
- **Lesson:** Lesson 1: Thực hành phân tích khách hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
MoMo sở hữu hơn 30 triệu người dùng nhưng đang đối mặt với sự cạnh tranh khốc liệt từ các ứng dụng ngân hàng số (Mobile Banking) tích hợp mã QR đa năng VietQR hoàn toàn miễn phí.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Phân tích Thấu hiểu Khách hàng (Customer Insights Specialist)

Phân tích dữ liệu người dùng trong 6 tháng qua cho thấy có 1.5 triệu tài khoản từng giao dịch thường xuyên đã chuyển sang trạng thái 'ngủ đông' (Inactive - không phát sinh giao dịch trong 45 ngày). Lý do chủ yếu: Các ngân hàng hiện nay chuyển tiền không mất phí và quét được mọi mã QR, khiến người dùng cảm thấy không cần nạp tiền trung gian vào ví MoMo. Bạn cần thiết kế hệ thống thấu hiểu nguyên nhân rời bỏ và xây dựng chiến lược phục hồi khách hàng (Churn Prevention & Win-back Strategy).

## 4. Dữ liệu / Thông tin đầu vào
| Phân khúc người dùng suy giảm giao dịch | Quy mô tài khoản | Dữ liệu nhật ký giao dịch trước khi ngưng hoạt động |
| :--- | :--- | :--- |
| **Nhóm Chuyển tiền & Thanh toán QR** | 850,000 tài khoản | Tần suất quét mã giảm dần từ 15 lần/tháng xuống 1-2 lần/tháng rồi về 0 |
| **Nhóm Thanh toán Hóa đơn Tiện ích** | 400,000 tài khoản | Chỉ mở app vào ngày 28-30 hàng tháng, sau đó không phát sinh thêm thao tác |
| **Nhóm Mua sắm & Dịch vụ Giải trí** | 250,000 tài khoản | Tương tác cao trong các đợt tặng voucher, dừng hoàn toàn khi kết thúc ưu đãi |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế mô hình phát hiện sớm nguy cơ rời bỏ (Early Churn Warning Model)
Xác định 4 dấu hiệu suy giảm hành vi trên ứng dụng trước 15-30 ngày để can thiệp kịp thời.

### Nhiệm vụ 2: Định vị lại Giá trị độc bản của MoMo so với Mobile Banking
Làm rõ những tiện ích vượt trội mà ứng dụng ngân hàng không thể có: Ví trả sau, Quản lý tài chính cá nhân, Nuôi heo đất, Tích điểm thành viên.

### Nhiệm vụ 3: Thiết kế chiến dịch phục hồi khách hàng đa kênh tự động (Automated Win-back Campaign)
Xây dựng kịch bản 3 bước kích hoạt lại tài khoản: Push Notification cá nhân hóa, Gửi mã ưu đãi dịch vụ yêu thích, và Trải nghiệm tính năng mới.

### Nhiệm vụ 4: Thiết lập hệ thống đo lường hiệu quả phục hồi và chi phí chuyển đổi
Xác định công thức tính Chi phí thu hút lại khách hàng cũ (Cost per Reactivation) so với Doanh thu giữ chân.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Kiến trúc mô hình cảnh báo sớm nguy cơ rời mạng dựa trên dữ liệu lớn.
- Phần 2: Khung định vị giá trị khác biệt cạnh tranh với Mobile Banking.
- Phần 3: Kịch bản chiến dịch tự động kích hoạt tài khoản ngủ đông.
- Phần 4: Bảng tính toán hiệu quả kinh tế và chỉ số ROI giữ chân khách.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Phân tích nguyên nhân rời bỏ và mô hình cảnh báo sớm (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Xác định đúng các chỉ số hành vi suy giảm: Tần suất mở app, số dư ví bình quân, thời gian gián đoạn (2.0 điểm).
- Đánh giá khách quan sức ép cạnh tranh thực tế từ mạng lưới VietQR của các ngân hàng thương mại (1.5 điểm).

2. Tiêu chí 2: Thiết kế giải pháp tạo giá trị khác biệt vượt trội (3.5 điểm)
- Tập trung vào các sản phẩm độc quyền của MoMo như Ví Trả Sau và Tiết kiệm Thông minh Túi Thần Tài (2.0 điểm).
- Cơ chế cá nhân hóa thông điệp dựa trên lịch sử chi tiêu thực tế của từng khách hàng (1.5 điểm).

3. Tiêu chí 3: Mô hình kinh tế giữ chân khách hàng hiệu quả (3.0 điểm)
- Công thức tính toán rõ ràng: `Chi phí kích hoạt lại (CPR) <= Doanh thu ròng kỳ vọng thu hồi được sau phục hồi` (1.5 điểm).
- Thiết kế KPI tỷ lệ kích hoạt thành công mục tiêu đạt tối thiểu 20-25% trên tập khách hàng mục tiêu (1.5 điểm).

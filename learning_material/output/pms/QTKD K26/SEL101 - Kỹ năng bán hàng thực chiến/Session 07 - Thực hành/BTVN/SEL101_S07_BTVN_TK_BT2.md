# Bài tập về nhà: Thiết kế kiến trúc phễu tiếp cận bán chéo qua điện thoại (Cross-selling Tele-outreach Engine) cho Ví MoMo

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S07_L01_BTVN_TK_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 07 - Thực hành
- **Lesson:** Thực hành kỹ năng tiếp cận khách hàng trực tiếp và qua điện thoại
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
MoMo muốn nâng cao tỷ lệ người dùng sử dụng các sản phẩm tài chính giá trị cao (Ví Trả Sau, Bảo hiểm Xe máy, Tiết kiệm Túi Thần Tài) thông qua đội ngũ tiếp cận qua điện thoại hỗ trợ chuyên sâu.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Trung tâm Tiếp cận Dữ liệu Khách hàng Tài chính

Người dùng mở ứng dụng MoMo chủ yếu để chuyển tiền hoặc thanh toán hóa đơn. Nếu nhân viên telesale gọi điện chào bán bảo hiểm hoặc dịch vụ tài chính một cách ngẫu nhiên, người dùng sẽ rất phiền lòng và đánh giá là cuộc gọi spam. Bạn cần thiết kế một hệ sinh thái tiếp cận dựa trên dữ liệu hành vi (Behavioral Triggered Outreach Engine) – chỉ kích hoạt cuộc gọi thoại đúng vào thời điểm khách hàng vừa phát sinh một hành vi kích hoạt nhu cầu cụ thể trên ứng dụng.

## 4. Dữ liệu / Thông tin đầu vào
| Hành vi kích hoạt trên App MoMo (Trigger Event) | Nhu cầu tài chính tiềm ẩn | Thời điểm vàng kích hoạt cuộc gọi hỗ trợ | Sản phẩm bán chéo tương thích |
| :--- | :--- | :--- | :--- |
| Khách thanh toán đơn Shopee 2 triệu bị từ chối do hết tiền ví | Cần nguồn tiền dự phòng khẩn cấp không cần nạp tiền | Trong vòng 10 phút sau giao dịch thất bại | Ví Trả Sau hạn mức 3 triệu miễn lãi 45 ngày |
| Khách vừa tra cứu thông tin bảo hiểm xe máy nhưng thoát ra | Quan tâm bảo hiểm nhưng băn khoăn về quyền lợi hoặc cách nhận thẻ | Trong vòng 2 giờ cùng ngày | Bảo hiểm xe máy điện tử nhận bồi thường online trong 5 phút |
| Khách để số dư trong ví trên 20 triệu không sinh lãi | Chưa biết cách tối ưu hóa tiền nhàn rỗi hàng ngày | Sáng ngày hôm sau | Túi Thần Tài sinh lời mỗi ngày theo lãi suất 5%/năm |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế Kiến trúc Dòng sự kiện Kích hoạt Tiếp cận (Event-driven Outreach Architecture)
Mô tả cơ chế truyền dữ liệu từ ứng dụng MoMo qua hệ thống CEP (Complex Event Processing) đến màn hình tổng đài viên.

### Nhiệm vụ 2: Quy định Bộ Quy tắc Đạo đức và Tần suất Tiếp xúc (Contact Frequency & Ethics Policy)
Thiết lập nguyên tắc vàng: Không gọi quá 1 cuộc/tháng nếu khách không đồng ý, không gọi trước 8h30 sáng và sau 20h00 tối.

### Nhiệm vụ 3: Thiết kế kịch bản cuộc gọi đóng vai 'Chuyên viên Hỗ trợ Sự cố Giao dịch'
Bắt đầu cuộc gọi bằng việc hỏi thăm về giao dịch thanh toán vừa bị gián đoạn để mở đường giới thiệu giải pháp Ví Trả Sau.

### Nhiệm vụ 4: Thiết lập hệ thống chỉ số đo lường hiệu suất và sự hài lòng
Xác định các chỉ số: Tỷ lệ nhấc máy (Pick-up Rate), Tỷ lệ chuyển đổi thành công (Conversion Rate), và Tỷ lệ khiếu nại làm phiền (Opt-out/Spam Rate < 0.5%).

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Kiến trúc luồng sự kiện thời gian thực kích hoạt cuộc gọi tiếp cận.
- Phần 2: Bộ quy chế đạo đức bảo vệ quyền riêng tư người dùng MoMo.
- Phần 3: Kịch bản cuộc gọi hỗ trợ chuyển hóa sự cố thành cơ hội bán chéo.
- Phần 4: Hệ thống KPI định lượng và cơ chế kiểm soát ngưỡng spam an toàn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến trúc công nghệ tiếp cận dựa trên dữ liệu hành vi chuyên nghiệp (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Hiểu đúng bản chất của Event-Driven Marketing: Tiếp cận đúng người, đúng thời điểm, đúng nhu cầu (2.0 điểm).
- Mô hình kích hoạt cuộc gọi trong khung giờ vàng sau sự kiện tăng tỷ lệ chuyển đổi gấp 5 lần (1.5 điểm).

2. Tiêu chí 2: Đạo đức kinh doanh và trải nghiệm người dùng số an toàn, thuận tiện (3.5 điểm)
- Bộ quy chế kiểm soát tần suất cuộc gọi nghiêm ngặt, bảo vệ thương hiệu MoMo khỏi định kiến telesale rác (2.0 điểm).
- Cơ chế cho phép khách hàng nhấn phím từ chối nhận cuộc gọi tương tự vĩnh viễn (Opt-out) minh bạch (1.5 điểm).

3. Tiêu chí 3: Kỹ năng điều phối cuộc gọi hỗ trợ tự nhiên và hiệu quả (3.0 điểm)
- Tâm thế của nhân viên là người đi hỗ trợ tháo gỡ điểm nghẽn giao dịch cho khách (1.5 điểm).
- Chỉ số đo lường tỷ lệ khiếu nại spam được kiểm soát dưới 0.5% nghiêm ngặt (1.5 điểm).

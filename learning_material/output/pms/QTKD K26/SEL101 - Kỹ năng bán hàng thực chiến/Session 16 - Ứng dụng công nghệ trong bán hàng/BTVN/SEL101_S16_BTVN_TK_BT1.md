# Bài tập về nhà: Thiết kế Kế hoạch Khai thác Phần mềm CRM trong Bán hàng Ô tô VinFast

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S16_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 16 - Ứng dụng công nghệ trong bán hàng
- **Lesson:** Lesson 1: CRM & quản lý khách hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Showroom VinFast triển khai hệ thống phần mềm quản trị quan hệ khách hàng (CRM) nhằm hỗ trợ đội ngũ tư vấn quản lý thông tin khách hàng tiềm năng mua xe ô tô điện thông minh.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Tư vấn Bán hàng Ô tô Điện VinFast (Automotive Sales Consultant)

Mỗi tháng bạn tiếp nhận hàng chục lượt khách hàng quan tâm đến các dòng xe ô tô điện (VF 6, VF 7, VF 8) từ nhiều kênh: khách ghé showroom, khách đăng ký lái thử trên website, khách giới thiệu qua bạn bè. Nếu không ghi chép và phân loại dữ liệu bài bản trên phần mềm CRM, bạn sẽ rất dễ quên lịch hẹn lái thử, chăm sóc trùng lặp hoặc bỏ sót những khách hàng đang có nhu cầu mua xe gấp. Bạn hãy thiết kế Kế hoạch Khai thác và Vận hành Dữ liệu Khách hàng trên CRM (Sales CRM Operational Playbook) để tối ưu hóa hiệu suất làm việc cá nhân.

## 4. Dữ liệu / Thông tin đầu vào
| Giai đoạn trên Phễu CRM | Dữ liệu bắt buộc cập nhật vào hệ thống | Hành động tác nghiệp chuẩn của nhân viên |
| :--- | :--- | :--- |
| **Tiếp nhận Lead mới** | Họ tên, số điện thoại, dòng xe quan tâm, nguồn tiếp cận | Gọi điện xác nhận nhu cầu trong vòng 30 phút |
| **Đủ điều kiện (SQL)** | Khả năng tài chính, nhu cầu sạc tại nhà hay trạm công cộng | Gửi tài liệu báo giá và đặt lịch hẹn lái thử thực tế |
| **Trải nghiệm lái thử (Demo)** | Cảm nhận về độ vọt, độ êm, các tính năng ADAS yêu thích | Cập nhật phản hồi vào ghi chú CRM ngay sau buổi lái thử |
| **Gửi báo giá & Đàm phán** | Phương án trả góp, màu xe ưa thích, thời điểm dự kiến nhận xe | Thiết lập lịch tự động nhắc nhở gọi lại sau 48 giờ |
| **Ký hợp đồng & Đặt cọc** | Số khung, số máy, tiến độ giải ngân ngân hàng | Chuyển trạng thái Closed-Won và lên lịch chuẩn bị lễ bàn giao xe |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế quy trình ghi nhận và cập nhật thông tin khách hàng trên CRM
Mô tả chi tiết các trường thông tin cần nhập vào phần mềm CRM sau mỗi cuộc gọi hoặc buổi gặp trực tiếp để đảm bảo dữ liệu luôn 'sống' và chính xác.

### Nhiệm vụ 2: Xây dựng kịch bản chăm sóc tự động theo từng giai đoạn phễu bán hàng
Thiết kế các mốc thời gian thiết lập lời nhắc tự động (Task Reminder) trên CRM: Nhắc gọi sau lái thử 24 giờ, nhắc gửi thông tin ưu đãi sau 3 ngày, nhắc chúc mừng sinh nhật khách hàng.

### Nhiệm vụ 3: Thiết lập nguyên tắc bảo mật và quản trị dữ liệu khách hàng
Xác định 3 quy định bảo mật: Không xuất dữ liệu cá nhân ra máy tính ngoài, không chia sẻ thông tin cho bên thứ ba, và cập nhật trạng thái ngừng liên hệ khi khách hàng từ chối.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Quy trình 5 bước ghi nhận và chuẩn hóa dữ liệu khách hàng trên CRM.
- Phần 2: Kế hoạch thiết lập lịch nhắc nhở và kịch bản chăm sóc khách hàng tự động.
- Phần 3: Bản cam kết bảo mật dữ liệu khách hàng và tuân thủ quy định pháp luật.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Quy trình quản lý dữ liệu CRM bài bản, khoa học (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành (bảo mật tuyệt đối thông tin khách hàng theo Luật An toàn thông tin mạng).
- Các trường thông tin cập nhật đầy đủ, phục vụ đắc lực cho việc tư vấn cá nhân hóa (2.0 điểm).
- Quy trình ghi chú sau mỗi điểm chạm rõ ràng, có tính kỷ luật cao (1.5 điểm).

2. Tiêu chí 2: Thiết kế lịch trình chăm sóc tự động thông minh (3.5 điểm)
- Phân bổ tần suất liên hệ hợp lý, tránh làm phiền khách hàng (2.0 điểm).
- Lời nhắc tự động gắn liền với các mốc hành động then chốt trong phễu bán hàng (1.5 điểm).

3. Tiêu chí 3: Cam kết bảo mật dữ liệu nghiêm ngặt (3.0 điểm)
- Đưa ra các giải pháp thực tế bảo vệ dữ liệu cá nhân của người mua xe (1.5 điểm).
- Thể hiện đạo đức nghề nghiệp và tác phong làm việc chuẩn mực (1.5 điểm).

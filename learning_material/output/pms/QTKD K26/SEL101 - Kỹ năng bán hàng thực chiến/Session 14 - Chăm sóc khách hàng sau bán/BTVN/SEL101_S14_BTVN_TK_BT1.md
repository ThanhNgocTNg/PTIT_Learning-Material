# Bài tập về nhà: Thiết kế hệ thống đo lường trải nghiệm khách hàng toàn diện CSAT, CES, NPS cho Ngân hàng MB

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S14_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 14 - Chăm sóc khách hàng sau bán
- **Lesson:** Lesson 1: Nghệ thuật làm khách hài lòng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
MBBank phục vụ hơn 25 triệu khách hàng qua ứng dụng số App MBBank và mạng lưới chi nhánh trên toàn quốc.

## 3. Tình huống
**Vai trò của sinh viên:** Trưởng nhóm Tư vấn Tuyển dụng Cấp cao (Senior Recruitment Consultant)

Để thực hiện mục tiêu chiến lược trở thành 'Doanh nghiệp số, Tập đoàn tài chính dẫn đầu', Ban Lãnh đạo MBBank nhận thấy việc đo lường sự hài lòng không thể chỉ dựa vào một chỉ số đơn lẻ. Khách hàng giao dịch với MBBank qua cả kênh vật lý (Phòng giao dịch, SmartBank) và kênh số hóa (App MBBank). Bạn được giao trọng trách thiết kế một Khung Đo lường Trải nghiệm Khách hàng Toàn diện tích hợp bộ 3 chỉ số cốt lõi: CSAT (Hài lòng giao dịch), CES (Nỗ lực của khách hàng) và NPS (Lòng trung thành thương hiệu) kèm hệ thống phản hồi vòng kín (Closed-loop Feedback System).

## 4. Dữ liệu / Thông tin đầu vào
| Điểm chạm dịch vụ | Chỉ số đo lường chính | Câu hỏi khảo sát chuẩn hóa | Thang đo | Mục tiêu KPI năm 2026 |
| :--- | :--- | :--- | :--- | :--- |
| **Giao dịch nộp/rút tiền tại Quầy** | CSAT (Customer Satisfaction) | 'Quý khách hài lòng như thế nào với tốc độ và thái độ phục vụ của Giao dịch viên hôm nay?' | Thang 1 - 5 sao | >= 92% hài lòng (4-5 sao) |
| **Mở tài khoản số đẹp / eKYC trên App MBBank** | CES (Customer Effort Score) | 'MBBank đã giúp Quý khách hoàn tất mở tài khoản một cách dễ dàng đến mức nào?' | Thang 1 - 7 điểm (Rất khó -> Rất dễ) | Điểm trung bình >= 6.2 / 7.0 |
| **Trải nghiệm tổng thể dịch vụ Ngân hàng MB** | NPS (Net Promoter Score) | 'Trên thang điểm từ 0 đến 10, Quý khách sẵn sàng giới thiệu MBBank cho bạn bè, đồng nghiệp ở mức độ nào?' | Thang 0 - 10 điểm | Điểm NPS >= +65 |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế kiến trúc hệ thống đo lường 3 chỉ số CSAT - CES - NPS
Lập luận rõ mục đích sử dụng, ưu nhược điểm và thời điểm kích hoạt khảo sát của từng chỉ số trên kênh số và kênh quầy.

### Nhiệm vụ 2: Xây dựng cơ chế Phản hồi Vòng kín (Closed-loop Feedback System)
Mô tả quy trình xử lý tín hiệu cảnh báo đỏ (Red Alerts) khi khách hàng đánh giá NPS 0-6 điểm hoặc CES dưới 3 điểm: Đơn vị nào tiếp nhận, liên hệ lại trong bao lâu và khắc phục ra sao.

### Nhiệm vụ 3: Thiết kế Bảng điều khiển quản trị (Executive CX Dashboard)
Mô tả cấu trúc hiển thị dữ liệu thời gian thực cho Ban Giám đốc và các Chi nhánh để thúc đẩy cải tiến chất lượng liên tục.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Kiến trúc Khung đo lường trải nghiệm khách hàng tích hợp 3 chỉ số.
- Phần 2: Quy trình vận hành hệ thống phản hồi vòng kín (Closed-loop Feedback Protocol).
- Phần 3: Thiết kế mô hình Bảng điều khiển CX Dashboard và cơ chế gắn KPI nhân sự.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến trúc hệ thống đo lường khoa học, chuẩn mực quốc tế (5.0 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Phân định rõ rệt vai trò của CSAT (giao dịch tức thời), CES (độ tiện lợi thao tác số), và NPS (lòng trung thành quan hệ) (2.5 điểm).
- Công thức tính toán từng chỉ số chuẩn xác mạch lạc (Công thức NPS = % Promoters - % Detractors) (2.5 điểm).

2. Tiêu chí 2: Cơ chế phản hồi vòng kín và tính ứng dụng thực tiễn cao (5.0 điểm)
- Quy trình xử lý phản hồi tiêu cực (Red Alerts) có mốc thời gian phản ứng cụ thể dưới 24h, phân định rõ trách nhiệm (2.5 điểm).
- Mô hình Dashboard trực quan hóa dữ liệu theo thời gian thực phục vụ ra quyết định điều hành ngân hàng (2.5 điểm).

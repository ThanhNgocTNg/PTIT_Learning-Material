# Bài tập về nhà: Thiết kế hệ thống đàm phán hợp đồng dịch vụ Trung tâm Dữ liệu Dự phòng (Disaster Recovery) cho CMC Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S10_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 10 - Thực hành
- **Lesson:** Thực hành đàm phán bán hàng và thương lượng điều khoản hợp đồng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
CMC Telecom đàm phán hợp đồng cung cấp dịch vụ Trung tâm Dữ liệu Dự phòng phục hồi sau sự cố (Disaster Recovery Center - DR Site) trị giá 1 triệu USD/năm cho một công ty chứng khoán thuộc top 3 thị phần tại Việt Nam.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Tư vấn Giải pháp Công nghệ (Solutions Consultant)

Một công ty chứng khoán có hàng trăm ngàn lệnh giao dịch cổ phiếu mỗi giây bắt buộc phải có một trung tâm dữ liệu dự phòng đặt cách xa trụ sở chính tối thiểu 30km để phòng ngừa sự cố mất điện toàn thành phố hoặc hỏa hoạn. Ban Điều hành và Giám đốc Công nghệ của công ty chứng khoán đưa ra các yêu cầu đàm phán cực kỳ khắc nghiệt: Thời gian phục hồi hoạt động sau sự cố (RTO - Recovery Time Objective) phải dưới 15 giây, Mức tổn thất dữ liệu tối đa cho phép (RPO - Recovery Point Objective) phải bằng 0 (Zero Data Loss), đồng thời yêu cầu CMC Telecom phải bồi thường toàn bộ thiệt hại giảm giá cổ phiếu của nhà đầu tư nếu hệ thống dự phòng không kích hoạt kịp thời. Bạn cần thiết kế một hệ sinh thái đàm phán hợp đồng mức dịch vụ dự phòng phục hồi sự cố nghiêm trọng (Disaster Recovery Service Level Agreement - DR-SLA) chuẩn mực bảo vệ an toàn pháp lý cho CMC Telecom.

## 4. Dữ liệu / Thông tin đầu vào
| Chỉ số kỹ thuật khắc nghiệt đòi hỏi | Rủi ro kỹ thuật và pháp lý đối với CMC | Đề xuất đàm phán chuẩn mực của CMC Telecom |
| :--- | :--- | :--- |
| **Thời gian phục hồi hệ thống RTO < 15s**| Không khả thi với hệ thống cơ sở dữ liệu giao dịch chứng khoán khổng lồ | RTO cam kết dưới 3 phút cho các dịch vụ cốt lõi, 15 phút cho toàn bộ hệ sinh thái |
| **Mức tổn thất dữ liệu RPO = 0 mạch lạc**| Độ trễ truyền dẫn cáp quang giữa 2 miền Bắc Nam luôn có độ trễ vật lý vài mili-giây | RPO < 1 giây đối với dữ liệu giao dịch khớp lệnh, loại trừ trường hợp bất khả kháng do thiên tai gây đứt gãy tuyến cáp quang trục đất liền liên tỉnh |
| **Bồi thường thiệt hại biến động giá cổ phiếu**| Thiệt hại gián tiếp mang tính đầu cơ thị trường vô hạn | Giới hạn trách nhiệm bồi thường tối đa bằng 6 tháng phí dịch vụ thực tế chi trả |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế Ma trận Đàm phán Chỉ số RTO & RPO Khoa học và Khả thi
Phân tích giới hạn vật lý của đường truyền viễn thông và thiết lập các ngưỡng RTO/RPO được chứng minh bằng thực nghiệm.

### Nhiệm vụ 2: Thiết lập Quy chế Diễn tập Chuyển đổi Dự phòng Định kỳ (Annual DR Drill Protocol)
Quy định mỗi năm hai bên cùng phối hợp tổ chức 2 đợt diễn tập giả lập sự cố diện rộng vào ngày thứ Bảy khi sàn chứng khoán đóng cửa.

### Nhiệm vụ 3: Lập luận Pháp lý Loại trừ Thiệt hại Thị trường Tài chính Gián tiếp
Xây dựng điều khoản miễn trừ trách nhiệm đối với các biến động giá cổ phiếu trên sàn HoSE/HNX, chỉ bồi thường chi phí phục hồi dữ liệu trực tiếp.

### Nhiệm vụ 4: Soạn thảo kịch bản đối thoại phiên đàm phán bảo vệ hợp đồng trước Hội đồng Quản trị Chứng khoán
Lời đối thoại của chuyên gia an ninh dữ liệu cấp cao, khẳng định cam kết bảo vệ sinh mệnh giao dịch tài chính cho thị trường vốn Việt Nam.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Kiến trúc Ma trận Đàm phán Chỉ số Dự phòng Sự cố nghiêm trọng RTO/RPO.
- Phần 2: Quy chuẩn Diễn tập Chuyển đổi Dự phòng (DR Drill Protocol) bán niên.
- Phần 3: Lập luận pháp lý loại trừ thiệt hại gián tiếp tài chính và giới hạn bồi thường.
- Phần 4: Kịch bản đàm phán thượng đỉnh với Hội đồng Quản trị Công ty Chứng khoán.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến thức công nghệ hạ tầng trung tâm dữ liệu chuẩn mực (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Hiểu đúng và phân tích chuẩn xác cơ chế hoạt động của RTO, RPO và nhân bản dữ liệu Active-Active (2.0 điểm).
- Bác bỏ yêu cầu phi lý RPO = 0 dựa trên các quy luật vật lý về độ trễ truyền dẫn quang học (1.5 điểm).

2. Tiêu chí 2: Thiết lập quy chế kiểm thử thực tế và an toàn (3.5 điểm)
- Quy trình diễn tập chuyển đổi dự phòng giả lập sự cố diện rộng định kỳ bảo đảm hệ thống luôn sẵn sàng tác chiến (2.0 điểm).
- Biên bản nghiệm thu diễn tập là căn cứ xác nhận năng lực kỹ thuật của CMC Telecom (1.5 điểm).

3. Tiêu chí 3: Bản lĩnh đàm phán pháp lý bảo vệ doanh nghiệp (3.0 điểm)
- Giữ vững Mức trần trách nhiệm bồi thường (Liability Cap) bảo vệ CMC khỏi các vụ kiện tụng tài chính chứng khoán (1.5 điểm).
- Ký kết hợp đồng cung cấp dịch vụ DR Site khẳng định vị thế hạ tầng viễn thông hàng đầu (1.5 điểm).

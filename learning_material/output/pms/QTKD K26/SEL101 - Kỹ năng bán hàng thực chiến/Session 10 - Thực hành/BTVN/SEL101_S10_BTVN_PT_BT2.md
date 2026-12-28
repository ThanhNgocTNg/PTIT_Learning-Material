# Bài tập về nhà: Phân tích tình huống đàm phán điều khoản tích hợp phần mềm Base HRM với hệ thống SAP ERP của nhà máy may mặc

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S10_L01_BTVN_PT_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 10 - Thực hành
- **Lesson:** Thực hành đàm phán bán hàng và thương lượng điều khoản hợp đồng
- **Mức độ:** Mức 3: Phân tích (PT) - Khá
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Base.vn đàm phán hợp đồng triển khai phân hệ Base HRM tích hợp với hệ thống SAP ERP sẵn có của một tổng công ty may mặc xuất khẩu 3,000 công nhân.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Tư vấn Giải pháp Công nghệ (Solutions Consultant)

Giám đốc Công nghệ Thông tin (CIO) của nhà máy may yêu cầu Base.vn phải cam kết viết cổng kết nối API đồng bộ dữ liệu hai chiều thời gian thực với SAP ERP mà không được tính thêm phí phát triển (trong khi chi phí kỹ thuật này ước tính 150 triệu VNĐ), đồng thời yêu cầu Base.vn phải chịu phạt nếu hệ thống SAP của họ bị chậm hoặc phát sinh lỗi do việc kết nối. Bạn cần phân tích ranh giới trách nhiệm kỹ thuật và xây dựng phương án đàm phán điều khoản tích hợp rõ ràng.

## 4. Dữ liệu / Thông tin đầu vào
| Yêu cầu của CIO Nhà máy may | Rủi ro kỹ thuật đối với Base.vn | Ràng buộc tài chính & Chính sách kỹ thuật của Base.vn | Chuẩn mực tích hợp phần mềm |
| :--- | :--- | :--- | :--- |
| **Viết API kết nối SAP miễn phí** | Tốn 2 tháng nhân lực lập trình viên cao cấp, chi phí 150 triệu | Tính phí kết nối 100 triệu, nhưng khấu trừ dần vào phí thuê bao năm thứ 2 và 3 | Công việc tùy biến tích hợp (Customization) bắt buộc phải tính phí độc lập |
| **Chịu trách nhiệm nếu SAP bị lỗi**| Rủi ro vô căn cứ do hệ thống SAP do đối tác thứ 3 vận hành | Phân định ranh giới trách nhiệm: Base chỉ chịu trách nhiệm trên dữ liệu gửi qua API | Biên bản phân định trách nhiệm kỹ thuật (Demarcation of Responsibility) |
| **Đồng bộ dữ liệu thời gian thực (Real-time)**| Máy chủ quá tải khi 3,000 công nhân quẹt thẻ cùng lúc | Đồng bộ theo đợt (Batch Processing) 15 phút/lần vào giờ tan ca | Tránh nghẽn băng thông hệ thống máy chủ nội bộ |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Phân tích rủi ro của việc nhận cam kết tích hợp hệ thống của bên thứ 3
Mổ xẻ nguyên nhân vì sao việc bảo lãnh cho sự ổn định của hệ thống SAP nằm ngoài tầm kiểm soát của Base.vn.

### Nhiệm vụ 2: Thiết kế Biên bản Phân định Ranh giới Kỹ thuật (Demarcation Protocol)
Xác định rõ ràng điểm kết thúc trách nhiệm của Base (khi dữ liệu được đẩy thành công lên cổng API) và điểm bắt đầu của SAP.

### Nhiệm vụ 3: Xây dựng phương án tài chính 'Khấu trừ phí tích hợp vào hợp đồng dài hạn'
Thuyết phục khách hàng ký hợp đồng 3 năm để được khấu trừ toàn bộ chi phí kết nối ban đầu.

### Nhiệm vụ 4: Soạn thảo kịch bản đối thoại đàm phán kỹ thuật với CIO
Lời thoại chuyên sâu về kiến trúc Microservices và cơ chế đồng bộ theo đợt (Batch Processing) tối ưu hóa máy chủ.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Phân tích rủi ro tích hợp hệ thống phần mềm kế thừa (Legacy ERP).
- Phần 2: Bản phân định ranh giới trách nhiệm dữ liệu (Demarcation Protocol).
- Phần 3: Cơ chế tài chính khấu trừ phí kỹ thuật theo thời gian sử dụng dài hạn.
- Phần 4: Kịch bản đàm phán đối thoại chuyên môn sâu sắc với CIO nhà máy.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến thức kiến trúc hệ thống công nghệ thông tin vững chắc (3.0 điểm)
- Hiểu đúng bản chất của kết nối API RESTful và cơ chế đồng bộ dữ liệu thời gian thực vs theo đợt (1.5 điểm).
- Từ chối chịu trách nhiệm cho các lỗi phát sinh bên trong hệ thống nội bộ của khách hàng một cách logic (1.5 điểm).

2. Tiêu chí 2: Thiết kế giải pháp tài chính thương mại thông minh (3.5 điểm)
- Biến chi phí tùy biến ban đầu thành đòn bẩy giữ chân khách hàng ký hợp đồng 3 năm (2.0 điểm).
- Đảm bảo Base.vn không phải bù lỗ chi phí lập trình viên (1.5 điểm).

3. Tiêu chí 3: Bản lĩnh đàm phán kỹ thuật ngang tầm (3.5 điểm)
- Phong thái chuyên gia kiến trúc giải pháp tự tin, thuyết phục CIO bằng các tiêu chuẩn quốc tế (2.0 điểm).
- Thiết lập mối quan hệ đồng nghiệp tôn trọng giữa hai đội ngũ kỹ thuật (1.5 điểm).

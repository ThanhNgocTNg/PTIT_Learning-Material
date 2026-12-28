# Bài tập về nhà: Thiết kế Sổ tay Xử lý Từ chối B2B theo mô hình L.A.C.E CMC Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S12_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 12 - Thực hành
- **Lesson:** Thực hành kỹ năng xử lý từ chối và phản bác
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
CMC Telecom cung cấp dịch vụ Internet Leased-line (kênh truyền Internet dùng riêng đối xứng 1:1) chất lượng cao dành cho các doanh nghiệp tài chính, chứng khoán và thương mại điện tử.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Kinh doanh Khách hàng Doanh nghiệp (B2B Account Executive)

Bạn đang chào bán gói dịch vụ Internet Leased-line tốc độ 100 Mbps cho một công ty Fintech quy mô 120 nhân sự với mức giá 15.000.000 VNĐ/tháng. Giám đốc Vận hành (COO) của khách hàng phản đối gay gắt: 'Bên anh đang dùng gói cáp quang doanh nghiệp thông thường của nhà mạng khác tốc độ tới 300 Mbps mà giá có 2.500.000 VNĐ/tháng. Gói của bên em băng thông chỉ bằng 1/3 mà giá đắt gấp 6 lần! Đừng lãng phí thời gian của anh nữa!'. Bạn hãy thiết kế Sổ tay Kịch bản Xử lý Từ chối B2B theo Mô hình L.A.C.E nhằm chứng minh sự khác biệt sống còn giữa Leased-line và Internet công cộng thông thường.

## 4. Dữ liệu / Thông tin đầu vào
| Tiêu chí kỹ thuật & Kinh tế | Internet Cáp quang Thông thường (FTTH) | Internet Dùng riêng (Leased-line CMC Telecom) |
| :--- | :--- | :--- |
| **Cam kết băng thông quốc tế** | Chia sẻ chung hạ tầng với hàng trăm thuê bao khác, tốc độ quốc tế chỉ từ 5 - 10 Mbps | Cam kết 100% băng thông đối xứng 1:1 độc quyền, không bị nghẽn giờ cao điểm |
| **Độ trễ & Tính ổn định kết nối** | Độ trễ cao, hay bị rớt mạng khi đứt cáp quang biển quốc tế | Độ trễ cực thấp (< 30ms đến Singapore), có 5 tuyến cáp biển dự phòng tự động |
| **Cam kết chất lượng dịch vụ (SLA)** | Hỗ trợ sửa chữa trong vòng 24 - 48 giờ làm việc khi có sự cố | Cam kết thời gian khắc phục sự cố dưới 2 giờ (SLA 99.99%), đền bù nếu vi phạm |
| **Thiệt hại tài chính khi mạng sập** | 1 giờ rớt mạng khiến giao dịch tài chính gián đoạn, thiệt hại hàng trăm triệu | Đảm bảo hệ thống giao dịch hoạt động liên tục 24/7/365 |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Ứng dụng mô hình L.A.C.E xây dựng quy trình ứng phó phản bác về giá B2B
Trình bày chi tiết 4 bước: (1) Lắng nghe không ngắt lời, (2) Ghi nhận rằng chi phí 15 triệu là khoản ngân sách đáng kể cần cân nhắc, (3) Làm rõ thiệt hại tài chính nếu hệ thống giao dịch của khách bị sập trong 1 giờ cao điểm, (4) Thuyết minh giá trị cam kết băng thông đối xứng và SLA 99.99%.

### Nhiệm vụ 2: Xây dựng Bảng phân tích chi phí rủi ro gián đoạn mạng (Downtime Cost Analysis)
Tính toán bài toán kinh tế: Một công ty Fintech giao dịch 2 tỷ đồng/ngày, nếu mạng FTTH rớt 2 giờ trong tuần thì thiệt hại đơn hàng và uy tín lớn gấp hàng chục lần khoản chênh lệch giá thuê kênh truyền.

### Nhiệm vụ 3: Thiết kế tài liệu đối chiếu kỹ thuật F-A-B 1 trang
Chuyển hóa 3 đặc tính kỹ thuật vượt trội (Băng thông đối xứng 1:1, 5 tuyến cáp biển dự phòng, SLA khắc phục trong 2 giờ) thành lợi ích vận hành sống còn cho khách hàng.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Quy trình xử lý phản đối giá cước B2B theo 4 bước chuẩn L.A.C.E.
- Phần 2: Bảng phân tích chi phí rủi ro gián đoạn mạng (Downtime Cost Analysis).
- Phần 3: Bản đối chiếu giải pháp kỹ thuật F-A-B dành cho Giám đốc Vận hành.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Vận dụng mô hình L.A.C.E bản lĩnh trong đàm phán B2B (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Giữ vững phong thái chuyên nghiệp trước thái độ gay gắt của khách hàng (2.0 điểm).
- Đặt câu hỏi khai thác đúng nỗi sợ gián đoạn giao dịch cốt lõi của doanh nghiệp (1.5 điểm).

2. Tiêu chí 2: Lập luận bài toán tài chính Downtime sắc bén (3.5 điểm)
- Chứng minh khoản chi phí 15 triệu/tháng thực chất là phí bảo hiểm an toàn cho doanh thu hàng tỷ đồng (2.0 điểm).
- Các số liệu tính toán chi phí rủi ro logic, có cơ sở thực tiễn vững chắc (1.5 điểm).

3. Tiêu chí 3: Tài liệu F-A-B chuyên nghiệp, thuyết phục (3.0 điểm)
- Diễn đạt ngôn ngữ kỹ thuật viễn thông thành ngôn ngữ an toàn kinh doanh rõ ràng (1.5 điểm).
- Cam kết SLA 2 giờ tạo dựng niềm tin tuyệt đối cho lãnh đạo cấp cao (1.5 điểm).

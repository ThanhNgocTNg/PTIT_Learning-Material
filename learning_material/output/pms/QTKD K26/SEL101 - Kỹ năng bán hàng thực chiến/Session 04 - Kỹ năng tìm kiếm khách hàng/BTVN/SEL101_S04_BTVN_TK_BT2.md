# Bài tập về nhà: Thiết kế hệ sinh thái tìm kiếm và định danh khách hàng mục tiêu cho giải pháp Cloud & Bảo mật CMC Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S04_L01_BTVN_TK_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 04 - Kỹ năng tìm kiếm khách hàng
- **Lesson:** Lesson 1: Tiêu chí đánh giá khách hàng tiềm năng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
CMC Telecom là đối tác viễn thông và điện toán đám mây cao cấp (Tier 3 Data Center) cung cấp CMC Cloud, dịch vụ kết nối bảo mật quốc tế và giải pháp an toàn thông tin SOC cho các định chế tài chính và Fintech.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Tư vấn Giải pháp Công nghệ (Solutions Consultant)

Thị trường tài chính số (Ngân hàng, Chứng khoán, Ví điện tử, Fintech) đang chịu sức ép tuân thủ nghiêm ngặt các quy định về an toàn an ninh mạng của Ngân hàng Nhà nước. Mỗi hợp đồng trung tâm dữ liệu và bảo mật có giá trị từ vài tỷ đến hàng chục tỷ đồng mỗi năm. Bạn cần thiết kế một hệ thống tìm kiếm, định danh và nuôi dưỡng các cơ hội kinh doanh lớn (Key Account Prospecting Engine).

## 4. Dữ liệu / Thông tin đầu vào
| Phân khúc định chế tài chính | Hiện trạng hạ tầng | Yêu cầu pháp lý & Bảo mật | Điểm nghẽn cần tháo gỡ |
| :--- | :--- | :--- | :--- |
| **Ngân hàng thương mại cổ phần**| Đang dùng hạ tầng On-premise kết hợp Hybrid Cloud | Tuân thủ thông tư 09/2020/TT-NHNN về an toàn CNTT | Dữ liệu nhạy cảm của khách hàng không được để thất thoát |
| **Công ty Chứng khoán top đầu** | Hệ thống giao dịch cần tốc độ micro-giây | Chống tấn công từ chối dịch vụ (DDoS) giờ giao dịch | Hệ thống nghẽn lệnh khi thị trường biến động mạnh |
| **Fintech Cho vay ngang hàng (P2P)**| Thuê server nước ngoài (AWS, Google Cloud) | Phải đặt dữ liệu người dùng tại Data Center tại Việt Nam | Chi phí thuê cloud quốc tế tăng cao khi tỷ giá USD biến động |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế Bản đồ Định danh Tài khoản Mục tiêu (Target Account Mapping)
Xác định danh sách 50 định chế tài chính tại Việt Nam và phân tích hiện trạng kiến trúc công nghệ thông tin của từng đơn vị.

### Nhiệm vụ 2: Thiết kế Khung Đánh giá Sẵn sàng An toàn Thông tin (Security Compliance & Readiness Checklist)
Xây dựng bộ tiêu chí tự đánh giá mức độ tuân thủ quy định bảo mật (theo Thông tư 09/2020/TT-NHNN và Luật Bảo vệ Dữ liệu Cá nhân) để làm tài liệu chuyên môn hỗ trợ khách hàng tự kiểm tra hệ thống, qua đó khơi gợi nhu cầu nâng cấp hạ tầng một cách hợp pháp và minh bạch.

### Nhiệm vụ 3: Thiết kế Hội thảo Bàn tròn Chuyên gia Kín (Closed-door Executive Roundtable)
Xây dựng sự kiện chuyên đề cao cấp 'Bảo vệ dữ liệu tài chính trước làn sóng tấn công AI' để thu hút Giám đốc Công nghệ (CTO) và Giám đốc An toàn thông tin (CISO) tham dự.

### Nhiệm vụ 4: Thiết kế quy trình phối hợp giữa Đội ngũ Bán hàng (Sales) và Chuyên gia Kỹ thuật (Solution Architect)
Xác lập quy chuẩn phối hợp từ khâu tiếp nhận yêu cầu, khảo sát hệ thống, thiết kế giải pháp kỹ thuật đến bảo vệ phương án trước HĐQT khách hàng.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Bản đồ định danh 50 tài khoản tài chính mục tiêu.
- Phần 2: Quy trình phát hiện lỗ hổng an ninh mạng và xây dựng báo cáo cảnh báo.
- Phần 3: Kịch bản tổ chức Hội thảo Bàn tròn Kín dành cho CTO/CISO.
- Phần 4: Quy trình tác chiến phối hợp Sales - Solution Architect chuẩn mực.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Năng lực định vị và phân tích sâu sắc khách hàng tài chính (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Hiểu sâu các quy định pháp lý chuyên ngành ngân hàng và an toàn thông tin mạng tại Việt Nam (2.0 điểm).
- Phân tích đúng áp lực chuyển đổi từ On-premise sang Cloud an toàn (1.5 điểm).

2. Tiêu chí 2: Thiết kế sự kiện kết nối đẳng cấp và tạo niềm tin (3.5 điểm)
- Format hội thảo bàn tròn kín tạo không gian trao đổi thực chất giữa các chuyên gia hàng đầu (2.0 điểm).
- Nội dung thảo luận tập trung giải quyết bài toán chống tấn công DDoS và tối ưu chi phí lưu trữ (1.5 điểm).

3. Tiêu chí 3: Quy trình kỹ thuật tiền bán hàng (Pre-sales) bài bản (3.0 điểm)
- Sơ đồ phối hợp giữa vai trò thương mại của Sales và vai trò bảo chứng kỹ thuật của Kiến trúc sư giải pháp rõ ràng (1.5 điểm).
- Cam kết dịch vụ hạ tầng viễn thông SLA 99.99% đáp ứng chuẩn quốc tế (1.5 điểm).

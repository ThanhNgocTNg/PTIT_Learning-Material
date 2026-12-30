# Bài tập về nhà: Sáng tạo bộ tiêu chuẩn và đo lường chất lượng phòng chăm sóc khách hàng FPT Telecom

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S10_L01_BTVN_ST_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 10 - Kiểm soát và xử lý vấn đề trong quản trị

- **Lesson:** Lesson 1: Khái niệm, mục đích và nguyên tắc kiểm soát

- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD

- **Thời gian làm bài dự kiến:** 55 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Trung tâm Chăm sóc Khách hàng (Contact Center) của Công ty Cổ phần Viễn thông FPT (FPT Telecom) tiếp nhận trung bình hơn 35.000 cuộc gọi mỗi ngày từ khách hàng trên toàn quốc phản ánh về sự cố mạng Internet cáp quang, khiếu nại cước phí, và yêu cầu lắp đặt dịch vụ truyền hình. Đội ngũ tổng đài viên gồm hơn 300 nhân sự làm việc theo ca kíp 24/7.

Tuy nhiên, công tác kiểm soát chất lượng phục vụ của tổng đài viên hiện đang gặp khủng hoảng nghiêm trọng: Do thiếu bộ tiêu chuẩn dịch vụ chuẩn hóa và công cụ đo lường khách quan, các tổng đài viên làm việc rất tùy tiện. Nhiều nhân viên nói giọng thiếu năng lượng, ngắt lời khách hàng khi khách đang giải thích sự cố, cung cấp thông tin sai lệch về gói cước, hoặc tự ý dập máy khi gặp khách hàng khó tính. Điểm hài lòng khách hàng (CSAT) của tổng đài rơi xuống mức thấp kỷ lục 61%.

## 3. Tình huống

Sinh viên trong vai trò Trưởng Ban Quản lý Chất lượng Dịch vụ Khách hàng (Customer Experience Quality Assurance Lead) của FPT Telecom, nhận trách nhiệm thiết kế một Hệ thống Tiêu chuẩn và Đo lường Kiểm soát Chất lượng Cuộc gọi toàn diện.

Hệ thống mới cần giải quyết bài toán: Chuẩn hóa bộ tiêu chuẩn dịch vụ cuộc gọi (Service Standards), thiết lập thang đo và quy trình kiểm định chất lượng ngẫu nhiên (QA Auditing), và đề xuất giải pháp ứng dụng công nghệ Trí tuệ nhân tạo (AI Speech-to-Text &amp; Sentiment Analysis) để tự động hóa việc chấm điểm 100% cuộc gọi thay vì chỉ nghe lại 1% cuộc gọi thủ công như trước đây.

## 4. Dữ liệu / Thông tin đầu vào

Bảng phân tích các lỗi kỹ năng giao tiếp phổ biến của tổng đài viên FPT Telecom hiện tại:

| Nhóm hành vi giao tiếp | Tỷ lệ vi phạm qua mẫu kiểm tra | Hậu quả đối với trải nghiệm khách hàng |
| --- | --- | --- |
| **Không sử dụng lời chào chuẩn &amp; Xưng hô tên khách** | 42% cuộc gọi kiểm tra | Tạo cảm giác xa cách, thiếu sự tôn trọng và chuyên nghiệp |
| **Ngắt lời khi khách hàng đang trình bày sự cố** | 28% cuộc gọi kiểm tra | Làm khách hàng thêm bức xúc, gia tăng mức độ xung đột |
| **Không nhắc lại tóm tắt vấn đề và cam kết thời gian xử lý** | 55% cuộc gọi kiểm tra | Khách hàng không yên tâm, liên tục gọi lại giục giã nhiều lần |
| **Tỷ lệ xử lý dứt điểm ngay cuộc gọi đầu (FCR)** | Chỉ đạt 52% (Mục tiêu &gt; 80%) | Tăng tải cho tổng đài, lãng phí chi phí nhân công |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện hiện trạng và thiết lập Bộ tiêu chuẩn cuộc gọi chuẩn mực

Xây dựng Bộ Tiêu chuẩn Quy trình Cuộc gọi Chuẩn (Call Standards) gồm 4 giai đoạn bắt buộc:

- Giai đoạn 1: Lời chào mở đầu chuyên nghiệp (trong vòng 5 giây đầu).

- Giai đoạn 2: Lắng nghe chủ động và thấu cảm sự cố của khách hàng.

- Giai đoạn 3: Đưa ra giải pháp xử lý và cam kết thời gian kỹ thuật viên có mặt.

- Giai đoạn 4: Lời cảm ơn và chào kết thúc chuẩn mực.

### Nhiệm vụ 2: Thiết kế Phiếu chấm điểm kiểm soát chất lượng cuộc gọi (QA Scorecard)

Thiết kế Phiếu Chấm điểm QA với thang điểm 100 điểm, chia làm 4 tiêu chí cụ thể: Chào hỏi &amp; Tác phong (20 điểm), Kỹ năng lắng nghe &amp; Giao tiếp (30 điểm), Kiến thức nghiệp vụ &amp; Xử lý chính xác (30 điểm), Kết thúc cuộc gọi &amp; Cam kết (20 điểm). Liệt kê ít nhất 2 "Lỗi nghiêm trọng loại trừ" (Auto-fail) khiến cuộc gọi bị 0 điểm (ví dụ: xúc phạm khách hàng, cung cấp sai thông tin cước).

### Nhiệm vụ 3: Đánh giá đánh đổi chiến lược giữa thời lượng cuộc gọi và mức độ hài lòng

Phân tích sự đánh đổi chiến lược giữa hai chỉ số kiểm soát: Thời gian xử lý cuộc gọi trung bình (Average Handling Time - AHT ngắn giúp tiết kiệm chi phí nhân công) và Tỷ lệ xử lý dứt điểm sự cố ngay lần đầu (First Contact Resolution - FCR cao giúp khách hàng hài lòng tối đa). Lập luận chứng minh tại sao FPT Telecom nên ưu tiên FCR hơn AHT.

### Nhiệm vụ 4: Sáng tạo giải pháp kiểm soát tự động bằng công nghệ AI Speech Analytics

Đề xuất giải pháp kiểm soát chất lượng cuộc gọi ứng dụng Trí tuệ nhân tạo: Sử dụng mô hình nhận diện giọng nói tiếng Việt và phân tích sắc thái cảm xúc (Sentiment Analysis) để tự động phát hiện các cuộc gọi có dấu hiệu khách hàng nổi giận hoặc nhân viên to tiếng, kích hoạt cảnh báo thời gian thực gửi thẳng đến Trưởng ca để can thiệp kịp thời.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản đề án chuẩn hóa tiêu chuẩn và kiểm soát chất lượng chăm sóc khách hàng (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bộ tiêu chuẩn quy trình cuộc gọi 4 giai đoạn chuẩn mực.

- Phiếu chấm điểm QA Scorecard 100 điểm kèm danh mục lỗi Auto-fail.

- Phân tích đánh đổi chiến lược giữa chỉ số AHT và chỉ số FCR.

- Đề xuất giải pháp kiểm soát cuộc gọi tự động bằng AI Speech Analytics.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Năng lực chuẩn hóa Bộ tiêu chuẩn dịch vụ khách hàng (2.5 điểm)**

Thiết kế đầy đủ, chi tiết và chuyên nghiệp quy trình 4 giai đoạn cuộc gọi (1.25 điểm).

- Thể hiện được các mẫu câu thoại cụ thể, chuẩn mực cho viễn thông (1.25 điểm).

- **Tiêu chí 2: Thiết kế Phiếu chấm điểm QA Scorecard khoa học (3.0 điểm)**

Phân bổ thang điểm 100 điểm hợp lý vào 4 nhóm kỹ năng (1.5 điểm).

- Thiết lập được các điều khoản Auto-fail (Lỗi điểm liệt) sắc bén để bảo vệ uy tín thương hiệu (1.5 điểm).

- **Tiêu chí 3: Phân tích đánh đổi chiến lược chỉ số AHT vs FCR (2.5 điểm)**

Phân tích sâu sắc: Ép AHT quá ngắn khiến nhân viên giục khách cúp máy, dẫn đến khách phải gọi lại nhiều lần, làm tăng tổng chi phí vận hành và giảm độ hài lòng (1.5 điểm).

- Lập luận thuyết phục bảo vệ chiến lược tập trung vào First Contact Resolution (1.0 điểm).

- **Tiêu chí 4: Tính sáng tạo của giải pháp công nghệ AI kiểm soát (2.0 điểm)**

Đề xuất được cơ chế phân tích sắc thái giọng nói (Sentiment Analysis) và cảnh báo tức thời cho trưởng ca (1.25 điểm).

- Định dạng chuẩn Markdown, không từ cấm, tính khả thi thực tiễn cao (0.75 điểm).
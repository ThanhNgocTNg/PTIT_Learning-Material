# Bài tập về nhà: Phân tích ma trận đánh giá yếu tố nội bộ IFE tại Ngân hàng số Cake by VPBank

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S03_L01_BTVN_PT_BT3

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 03 - Nhận diện và Phân tích môi trường quản trị của doanh nghiệp

- **Lesson:** Lesson 1: Thực hành phân tích môi trường quản trị

- **Mức độ:** Mức 2: Phân tích (PT) - Trung bình

- **Thời gian làm bài dự kiến:** 45 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Cake by VPBank là một trong những ngân hàng số (Digital Bank) phát triển nhanh nhất tại Việt Nam, ra đời từ sự hợp tác chiến lược giữa Ngân hàng TMCP Việt Nam Thịnh Vượng (VPBank) và Công ty Cổ phần Be Group. Với mục tiêu phục vụ thế hệ trẻ (Gen Z và Millennials), Cake đã thu hút hơn 4 triệu người dùng nhờ quy trình mở tài khoản eKYC chỉ trong 2 phút, phát hành thẻ ATM miễn phí tận nhà và giao diện thân thiện, hiện đại. Tuy nhiên, ngân hàng số này đang đối mặt với bài toán cân bằng nội bộ giữa tốc độ tăng trưởng người dùng và hiệu quả kinh doanh thực tế.

## 3. Tình huống

Trong vai trò Chuyên viên Quản trị Hiệu suất &amp; Phân tích Chiến lược của Cake by VPBank, bạn được giao nhiệm vụ mổ xẻ Ma trận IFE của ngân hàng số. Dữ liệu cho thấy yếu tố "Trải nghiệm ứng dụng mượt mà và sự đón nhận nồng nhiệt của giới trẻ" được đánh giá là điểm mạnh vượt trội (Trọng số 0.35, Điểm phân loại 4 - Rất mạnh, Điểm có trọng số 1.40). Tuy nhiên, yếu tố "Tỷ lệ số dư tiền gửi không kỳ hạn (CASA) và mức độ sinh lời trên khách hàng" lại là điểm yếu nghiêm trọng (Trọng số 0.30, Điểm phân loại 1 - Rất yếu, Điểm có trọng số 0.30).

## 4. Dữ liệu / Thông tin đầu vào

Bảng tổng hợp dữ liệu Ma trận IFE của Cake by VPBank:

| Yếu tố nội bộ (Điểm mạnh &amp; Điểm yếu) | Trọng số (Weight: 0.0 - 1.0) | Điểm phân loại (Rating: 1 - 4) | Điểm có trọng số (Weighted Score) | Đặc điểm thực tế ghi nhận |
| --- | --- | --- | --- | --- |
| **S1: Ứng dụng mượt mà, định danh eKYC nhanh và thương hiệu trẻ trung** | 0.35 | 4 (Điểm mạnh lớn) | 0.35 * 4 = **1.40** | Thời gian mở tài khoản dưới 2 phút; điểm đánh giá trên App Store/Google Play đạt 4.6/5.0 sao. |
| **S2: Hậu thuẫn vốn và giấy phép ngân hàng mẹ VPBank** | 0.15 | 4 (Điểm mạnh lớn) | 0.15 * 4 = **0.60** | Đảm bảo an toàn thanh khoản và tuân thủ chuẩn tỷ lệ an toàn vốn Basel II. |
| **W1: Tỷ lệ người dùng duy trì số dư thấp, doanh thu bình quân/khách (ARPU) kém** | 0.30 | 1 (Điểm yếu lớn) | 0.30 * 1 = **0.30** | Hơn 65% tài khoản có số dư dưới 100.000 VNĐ; người dùng chủ yếu mở thẻ để nhận khuyến mãi rồi không hoạt động. |
| **W2: Danh mục sản phẩm tín dụng và đầu tư sinh lời còn hạn chế** | 0.20 | 2 (Điểm yếu nhỏ) | 0.20 * 2 = **0.40** | Mới chỉ cung cấp tiền gửi tiết kiệm và mở thẻ tín dụng hạn mức nhỏ; chưa có cho vay tiêu dùng thông minh quy mô lớn. |
| **TỔNG CỘNG** | **1.00** | - | **SUM = 2.70** | Điểm tổng thể đạt trên ngưỡng trung bình 2.50. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ phân tích chuyên sâu sau:

### Nhiệm vụ 1: Tính toán và đánh giá tổng điểm Ma trận IFE

Xác nhận tính chính xác của tổng điểm IFE (2.70 điểm); giải thích vì sao tổng điểm trên 2.50 chứng tỏ nội lực Cake ở mức trên trung bình nhưng tiềm ẩn rủi ro cơ cấu bất cân xứng lớn.

### Nhiệm vụ 2: Mổ xẻ nghịch lý "Hàng triệu người dùng nhưng doanh thu mỏng"

Phân tích nguyên nhân sâu xa dẫn tới điểm số 1 của yếu tố W1: Tại sao lượng tải app khổng lồ và người dùng trẻ (S1) lại không tự động chuyển hóa thành lợi nhuận và số dư tiền gửi cho ngân hàng?

### Nhiệm vụ 3: Phân tích cơ chế chuyển đổi giá trị khách hàng (Customer Lifetime Value - CLV)

Đề xuất cơ chế giúp Cake tận dụng Điểm mạnh S1 (trải nghiệm mượt mà) để từng bước xóa bỏ Điểm yếu W1 và W2: Làm thế nào để giữ chân khách hàng trẻ khi họ bắt đầu đi làm và có nhu cầu vay mua nhà/xe?

### Nhiệm vụ 4: Xây dựng giải pháp tăng tỷ lệ CASA và sản phẩm tín dụng vi mô

Đề xuất 02 tính năng mới hoặc sản phẩm tài chính cụ thể trên ứng dụng Cake (ví dụ: Tiết kiệm làm tròn giao dịch tiền thừa Piggy Bank, Vay thấu chi dựa trên lịch sử điểm tín dụng vi mô) nhằm nâng Rating của W1 từ 1 lên 3 sau 12 tháng.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích ma trận IFE ngân hàng số (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bảng tính toán ma trận IFE chi tiết kèm nhận định tổng quan.

- Phân tích nghịch lý tăng trưởng người dùng ảo vs chất lượng tài chính thực.

- Mô hình phễu chuyển đổi giá trị vòng đời khách hàng trẻ (CLV).

- Bộ 02 sáng kiến sản phẩm số nâng cao chỉ số CASA.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Tính toán và hiểu đúng bản chất ma trận IFE (2.5 điểm)**

Tính đúng: IFE = 1.40 + 0.60 + 0.30 + 0.40 = 2.70 điểm (0.5 điểm).

- Nhận xét đúng: Tổng điểm 2.70 vượt ngưỡng 2.50 chủ yếu nhờ sự đóng góp khổng lồ của yếu tố công nghệ S1 (1.40 điểm) (2.0 điểm).

- **Tiêu chí 2: Năng lực bóc tách nghịch lý kinh tế số (2.5 điểm)**

Phân tích sắc bén hiện tượng "Zombie Users" (khách hàng nhận khuyến mãi mở tài khoản rồi bỏ xó) (1.25 điểm).

- Làm rõ chi phí thu hút khách hàng mới (CAC) cao nhưng doanh thu ARPU quá thấp gây áp lực dòng tiền (1.25 điểm).

- **Tiêu chí 3: Chiều sâu tư duy quản trị tài chính ngân hàng (2.5 điểm)**

Giải thích tầm quan trọng của nguồn vốn rẻ CASA đối với biên lãi ròng (NIM) của ngân hàng (1.25 điểm).

- Phân tích chiến lược "Gắn bó từ thời sinh viên" để đón đầu dòng tiền lương khi họ đi làm (1.25 điểm).

- **Tiêu chí 4: Tính ứng dụng của các giải pháp sản phẩm số (2.5 điểm)**

Đề xuất các tính năng gamification hoặc tiết kiệm tích lũy tự động thực tế và hấp dẫn với Gen Z (1.5 điểm).

- Thiết lập chỉ tiêu đo lường: Nâng tỷ lệ tài khoản hoạt động thực chất (Active Users) lên trên 45% (1.0 điểm).
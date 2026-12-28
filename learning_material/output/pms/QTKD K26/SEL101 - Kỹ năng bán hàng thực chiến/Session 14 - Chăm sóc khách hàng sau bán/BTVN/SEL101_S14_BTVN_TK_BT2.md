# Bài tập về nhà: Thiết kế chiến lược Quản trị Giá trị Vòng đời Khách hàng CLV Maximization cho chuỗi WinMart

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S14_L01_BTVN_TK_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 14 - Chăm sóc khách hàng sau bán
- **Lesson:** Lesson 2: Giữ chân khách hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
WinMart vận hành hơn 3.600 siêu thị và cửa hàng tiện ích, phục vụ hơn 30 triệu lượt khách hàng mỗi tháng.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Quản trị Vòng đời Khách hàng Tập đoàn (Head of Customer Lifecycle Management)

Mô hình bán lẻ bách hóa đối mặt với sự cạnh tranh khốc liệt về giá và sự dịch chuyển sang mua sắm trực tuyến. Nhằm tối đa hóa Giá trị Vòng đời Khách hàng (Customer Lifetime Value - CLV) cho hệ sinh thái hội viên WIN, Ban Điều hành Masan yêu cầu bạn thiết kế một bản Chiến lược Toàn diện Quản trị Vòng đời Khách hàng qua 5 giai đoạn: Tiếp nhận (Acquisition) -> Kích hoạt (Activation) -> Phát triển (Growth/Upsell) -> Giữ chân (Retention) -> Tái kích hoạt (Re-activation).

## 4. Dữ liệu / Thông tin đầu vào
| Giai đoạn vòng đời | Mục tiêu chiến lược | Hành động can thiệp chính của WinMart | Chỉ số đo lường KPI |
| :--- | :--- | :--- | :--- |
| **1. Kích hoạt (Activation: 0 - 30 ngày)** | Biến người đăng ký mới thành người mua hàng thường xuyên | Tặng gói ưu đãi giảm 20% thịt sạch MEATDeli và rau củ WinEco cho 3 đơn hàng đầu | Tỷ lệ kích hoạt đơn hàng đầu tiên >= 70% |
| **2. Phát triển (Growth: Tháng 2 - 6)** | Tăng giá trị giỏ hàng và mở rộng danh mục ngành hàng | Gợi ý sản phẩm đồ gia dụng và hóa mỹ phẩm cá nhân hóa trên ứng dụng WinMart | Tăng số lượng ngành hàng mua từ 2.1 lên 3.8 ngành |
| **3. Giữ chân (Retention: Tháng 7 trở đi)** | Xây dựng thói quen mua sắm hàng tuần | Đặc quyền tích lũy điểm WIN 3% và hoàn tiền khi thanh toán qua ví Techcombank | Tỷ lệ duy trì hội viên (Retention Rate) >= 80% |
| **4. Cứu vãn (Win-back: Sau 60 ngày không mua)** | Kéo khách hàng có dấu hiệu rời bỏ quay lại chuỗi | Tự động gửi tin nhắn kèm voucher giảm 50k cho giỏ hàng quen thuộc của khách | Tỷ lệ kích hoạt lại thành công >= 25% |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Xây dựng mô hình toán học dự báo Giá trị Vòng đời Khách hàng CLV tại WinMart
Trình bày công thức tính toán: CLV = ARPU × (1 / Churn Rate) × Biên lợi nhuận gộp (%) và giải thích ý nghĩa các biến số.

### Nhiệm vụ 2: Thiết kế chiến lược hành động chi tiết cho 4 giai đoạn vòng đời
Mô tả cơ chế dữ liệu cá nhân hóa giúp đẩy mạnh bán chéo giữa thực phẩm tươi sống, hàng tiêu dùng nhanh và dịch vụ tài chính.

### Nhiệm vụ 3: Định lượng bài toán kinh tế nâng cao CLV
Chứng minh rằng việc giảm tỷ lệ rời bỏ (Churn Rate) từ 30% xuống 20% sẽ giúp tăng CLV thêm 50% cho tệp 1.000.000 hội viên tích cực.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Khung chiến lược Quản trị Vòng đời Khách hàng CLV tại WinMart.
- Phần 2: Kế hoạch can thiệp chi tiết qua 4 giai đoạn từ Kích hoạt đến Giữ chân.
- Phần 3: Mô hình toán học định lượng tác động tài chính của việc giảm Churn Rate đến CLV.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Thiết kế chiến lược vòng đời khách hàng toàn diện, bài bản (5.0 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Bao quát đầy đủ các giai đoạn phát triển khách hàng, gắn kết sản phẩm trong hệ sinh thái Masan (2.5 điểm).
- Mỗi giai đoạn đều có mục tiêu, hành động và chỉ số đo lường KPI định lượng rõ ràng (2.5 điểm).

2. Tiêu chí 2: Năng lực mô hình hóa tài chính và tính toán giá trị kinh tế (5.0 điểm)
- Trình bày chuẩn mực công thức CLV và phân tích độ nhạy của Churn Rate (2.5 điểm).
- Chứng minh toán học chính xác: Khi Churn giảm từ 30% về 20%, vòng đời trung bình tăng từ 1/0.3 = 3.33 năm lên 1/0.2 = 5.0 năm, dẫn đến CLV tăng đúng (5.0 - 3.33)/3.33 = 50.15% (2.5 điểm).

# Bài tập về nhà: Phân tích dữ liệu ma trận RFM để phân loại nhóm khách hàng VIP và khách hàng nguy cơ tại Biti's

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S14_L01_BTVN_PT_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 14 - Chăm sóc khách hàng sau bán
- **Lesson:** Lesson 2: Giữ chân khách hàng
- **Mức độ:** Mức 3: Phân tích (PT) - Khá
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Biti's sở hữu cơ sở dữ liệu khách hàng thành viên hơn 2.000.000 người mua sắm qua kênh showroom và website thương mại điện tử.

## 3. Tình huống
**Vai trò của sinh viên:** Trưởng nhóm Phân tích Dữ liệu Khách hàng (CRM Lead)

Hệ thống CRM của Biti's ghi nhận doanh thu từ nhóm khách hàng cũ tái mua đang sụt giảm 15% trong 6 tháng qua. Ban Giám đốc yêu cầu bộ phận CRM phân tích dữ liệu mua sắm theo mô hình RFM (Recency - Thời gian mua gần nhất, Frequency - Tần suất mua, Monetary - Tổng giá trị chi tiêu) để bóc tách 4 phân khúc khách hàng chiến lược: Khách hàng Kim Cương (Champions), Khách hàng Thường Xuyên (Loyal Customers), Khách hàng Nguy cơ Rời bỏ (At Risk), và Khách hàng Đã Ngủ đông (Lost/Hibernating).

## 4. Dữ liệu / Thông tin đầu vào
Thang chấm điểm chuẩn của hệ thống CRM (1 đến 5 điểm):
- **R (Recency):** Dưới 30 ngày (5đ) | 31–90 ngày (4đ) | 91–180 ngày (3đ) | 181–365 ngày (2đ) | Trên 365 ngày (1đ).
- **F (Frequency):** Trên 12 lần/năm (5đ) | 7–12 lần/năm (4đ) | 4–6 lần/năm (3đ) | 2–3 lần/năm (2đ) | 1 lần/năm (1đ).
- **M (Monetary):** Trên 50 triệu VNĐ/năm (5đ) | 25–50 triệu VNĐ/năm (4đ) | 10–25 triệu VNĐ/năm (3đ) | 3–10 triệu VNĐ/năm (2đ) | Dưới 3 triệu VNĐ/năm (1đ).

| Phân khúc khách hàng RFM | Điểm R (Ngày mua gần nhất) | Điểm F (Số đơn hàng/năm) | Điểm M (Tổng chi tiêu/năm) | Số lượng khách hàng | % Đóng góp doanh thu | Trạng thái hành vi thực tế |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Champions (Khách Kim Cương)** | Dưới 30 ngày (Điểm 5) | Trên 12 lần (Điểm 5) | Trên 50.000.000 VNĐ (Điểm 5) | 25.000 | 38% | Mua sỉ/mua cho đại gia đình liên tục, sẵn sàng đón nhận mọi bộ sưu tập Biti's Hunter |
| **2. Loyal Customers (Thường Xuyên)** | Từ 31 đến 90 ngày (Điểm 4) | Từ 7 đến 12 lần (Điểm 4) | Từ 25.000.000 đến 50.000.000 VNĐ (Điểm 4) | 80.000 | 32% | Hài lòng với chất lượng sản phẩm, mua sắm định kỳ cho bản thân và gia đình |
| **3. At Risk (Có nguy cơ rời bỏ)** | Từ 181 đến 365 ngày (Điểm 2) | Từ 4 đến 6 lần (Điểm 3) | Từ 10.000.000 đến 25.000.000 VNĐ (Điểm 3) | 120.000 | 18% | Từng mua hàng đều đặn nhưng đã nhiều tháng không quay lại cửa hàng |
| **4. Hibernating (Ngủ đông)** | Trên 365 ngày (Điểm 1) | Đúng 1 lần (Điểm 1) | Dưới 3.000.000 VNĐ (Điểm 1) | 300.000 | 12% | Chỉ mua 1 lần duy nhất trong đợt giảm giá xả hàng rồi dừng tương tác |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Giải thích cấu trúc và nguyên lý phân tầng của mô hình RFM
Làm rõ vì sao việc kết hợp 3 biến số R, F, M giúp doanh nghiệp tránh lãng phí ngân sách tiếp thị đại trà.

### Nhiệm vụ 2: Phân tích đặc tính hành vi và rủi ro của nhóm khách hàng At Risk
Đánh giá thiệt hại tài chính nếu 120.000 khách hàng At Risk rời bỏ thương hiệu Biti's.

### Nhiệm vụ 3: Thiết kế chiến lược can thiệp tiếp thị riêng biệt cho từng phân khúc
Đề xuất chương trình chăm sóc đặc quyền cho nhóm Champions và chiến dịch kích hoạt lại (Re-activation Campaign) cho nhóm At Risk.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Nguyên lý phân tích RFM trong quản trị cơ sở dữ liệu khách hàng.
- Phần 2: Báo cáo phân tích chuyên sâu 4 phân khúc khách hàng Biti's.
- Phần 3: Kế hoạch hành động tiếp thị cá nhân hóa cho từng nhóm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Nắm vững và phân tích chuẩn xác ma trận RFM (5.0 điểm)
- Hiểu đúng bản chất của Recency, Frequency, Monetary và cách tính điểm phân hạng theo thang 1–5 (2.5 điểm).
- Đánh giá định lượng chính xác quy mô và mức độ ảnh hưởng doanh thu của nhóm At Risk (2.5 điểm).

2. Tiêu chí 2: Thiết kế giải pháp phân khúc khách hàng sáng tạo và hiệu quả (5.0 điểm)
- Chiến lược chăm sóc nhóm Champions tạo ra cảm giác tự hào và đặc quyền cá nhân (2.5 điểm).
- Chiến dịch tái kích hoạt nhóm At Risk có thông điệp chạm đúng nhu cầu (voucher chào đón quay trở lại, khảo sát lý do ngừng mua) (2.5 điểm).

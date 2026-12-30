# Bài tập về nhà: Xây dựng Data Analytics Agent tích hợp công cụ phân tích tương quan và chẩn đoán sụt giảm doanh số

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S06_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 06 - Tư duy xây dựng Data Analytics Agent và tích hợp công cụ
- **Mức độ:** Mức 4: Vận dụng cao chuyên sâu (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Ban Giám đốc WinCommerce nhận thấy có sự chênh lệch lớn về hiệu quả kinh doanh giữa các cửa hàng: Có những cửa hàng lưu lượng khách vào xem (Foot traffic) rất đông nhưng số lượng giao dịch thành công (Transaction count) và doanh số lại thấp, dẫn đến lãng phí chi phí mặt bằng đắt đỏ.

## 3. Tình huống
Bạn hãy xây dựng một Data Analytics Agent tích hợp công cụ phân tích tương quan giữa Lưu lượng khách hàng, Số lượng giao dịch và Giá trị giỏ hàng trung bình (AOV = gross_sales / transaction_count). Agent phải tự động chỉ ra các cửa hàng có 'nghẽn phễu chuyển đổi' và xuất bản Báo cáo Chẩn đoán Điểm nghẽn.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu `datasets/winmart_weekly_sales.csv` chứa thông tin lưu lượng khách, số giao dịch và doanh số của chuỗi WinMart.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập cấu hình Agent tích hợp công cụ tính toán chỉ số tương quan:** Cấu hình System Prompt định hướng Agent phân tích hiệu suất chuyển đổi từ lượt khách sang doanh số.
- **Nhiệm vụ 2: Vận hành Agent phân tích tương quan đa biến trên Google Antigravity:** Ra lệnh cho Agent tính toán tỷ lệ chuyển đổi (Conversion Rate = transactions / foot_traffic) và giá trị giỏ hàng trung bình AOV cho từng cửa hàng.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Báo cáo Chẩn đoán Điểm nghẽn Doanh thu:** Trích xuất bản báo cáo phân tích chuyên sâu gồm ma trận hiệu suất, chỉ ra nhóm cửa hàng hoạt động dưới tiềm năng và giải pháp khắc phục.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Phân tích Tương quan & Bóc tách Điểm nghẽn Doanh thu (`traffic_sales_correlation_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt điều hành: Tổng quan tỷ lệ chuyển đổi và giá trị giỏ hàng trung bình toàn chuỗi.
  2. Bảng phân tích ma trận tương quan giữa Lưu lượng khách, Số giao dịch và Doanh thu từng điểm bán.
  3. Danh sách Top 3 cửa hàng bị 'nghẽn phễu' (Lưu lượng khách đông nhưng tỷ lệ mua hàng thấp bất thường).
  4. Đề xuất chiến lược của Agent: 03 giải pháp tối ưu trưng bày hàng hóa và thiết kế gói khuyến mãi tại quầy thu ngân để nâng cao AOV.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình phân tích tương quan của Agent (`correlation_analytics_prompt.md`).
- **Dung lượng tệp kết quả:** 450 - 650 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Cấu hình Agent và tích hợp công thức tính toán chuyển đổi chuẩn xác (3.0 điểm)
  - Agent hiểu đúng nghiệp vụ bán lẻ, tính đúng công thức Conversion Rate và AOV (1.5 điểm).
  - Thiết lập quy trình phân tích tương quan logic, gọi công cụ số học chuẩn mực (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Chẩn đoán do AI Agent xuất bản (4.5 điểm)
  - Báo cáo có đủ 4 phần cấu trúc, phân tích sâu sắc nguyên nhân nghẽn phễu (2.5 điểm).
  - Số liệu chỉ số AOV và Conversion Rate chính xác 100%, bảng ma trận trình bày trực quan (2.0 điểm).
- Tiêu chí 3: Giá trị thực tiễn của đề xuất cải thiện tỷ lệ chuyển đổi (2.5 điểm)
  - Các đề xuất tối ưu trưng bày và khuyến mãi tại quầy có tính thuyết phục cao (1.5 điểm).
  - Văn phong phân tích kinh doanh sắc bén, định dạng Markdown chuẩn mực (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

# Bài tập về nhà: Xây dựng AI Agent với Custom Skill 'kpi_calculator' tính toán 4 chỉ số tài chính bán lẻ WinMart+ TP.HCM

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S07_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 07 - Thực hành xây dựng Sales Data Analytics Agent
- **Mức độ:** Mức 2: Vận dụng thực tế (VDT) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Để đánh giá hiệu quả kinh doanh của 100 cửa hàng WinMart+ tại TP.HCM, Giám đốc Vận hành yêu cầu tính toán chính xác 4 chỉ số tài chính then chốt: Tổng doanh thu (GMV), Giá trị giỏ hàng trung bình (AOV), Tỷ suất lợi nhuận gộp (Gross Margin Rate) và Doanh thu trên mỗi mét vuông sàn bán hàng (Sales per Sqm).

## 3. Tình huống
Bạn hãy xây dựng một AI Agent trên Google Antigravity tích hợp Custom Skill `kpi_calculator`. Agent đọc dữ liệu giao dịch sạch và bảng thông tin diện tích cửa hàng, tự động tính toán 4 chỉ số trên và xuất bản Báo cáo Xếp hạng Hiệu suất 100 Cửa hàng.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu bán hàng POS và tệp thông tin cửa hàng `datasets/winmart_hcm_stores.csv` (chứa diện tích sàn và địa chỉ quận/huyện).

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập Custom Skill 'kpi_calculator' với công thức định lượng chuẩn:** Khai báo công thức tính toán 4 chỉ số KPI và các quy tắc kiểm tra tính hợp lý (Sanity Checks) để ngăn ngừa sai số chia cho 0.
- **Nhiệm vụ 2: Vận hành Agent kết hợp dữ liệu bán hàng và thông tin diện tích cửa hàng:** Ra lệnh cho Agent tính toán bộ chỉ số KPI cho toàn bộ 100 cửa hàng, sắp xếp theo thứ tự doanh thu giảm dần.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Báo cáo Xếp hạng KPI:** Trích xuất tệp báo cáo hoàn chỉnh do Agent tạo ra kèm bảng xếp hạng phân vị (Top 10 xuất sắc nhất và Top 10 cần cải thiện).

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Chỉ số KPI & Xếp hạng 100 Cửa hàng WinMart+ TP.HCM (`winmart_kpi_ranking_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt chỉ số KPI toàn mạng lưới 100 cửa hàng (Tổng GMV, AOV bình quân, Gross Margin Rate trung bình toàn mạng).
  2. Bảng xếp hạng Top 10 cửa hàng có doanh thu/m2 sàn cao nhất TP.HCM.
  3. Bảng danh sách Top 10 cửa hàng có hiệu suất thấp nhất kèm diện tích và địa bàn quận/huyện.
  4. Nhận xét so sánh hiệu quả kinh doanh giữa các quận trung tâm (Quận 1, Quận 3) và các quận ven đô (Bình Chánh, Hóc Môn).
- **Tệp cấu hình đính kèm:** 01 Thư mục Custom Skill `skills/kpi_calculator/`.
- **Dung lượng tệp kết quả:** 400 - 550 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Đóng gói Custom Skill 'kpi_calculator' chuẩn xác (3.0 điểm)
  - Công thức tính 4 chỉ số KPI đúng chuẩn kế toán bán lẻ (1.5 điểm).
  - Có cơ chế Sanity Checks chặn lỗi chia cho 0 hoặc biên lợi nhuận âm (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo do AI Agent xuất bản (4.5 điểm)
  - Báo cáo có đủ 4 khối cấu trúc chuẩn, trình bày đẹp mắt và khoa học (2.5 điểm).
  - Bảng xếp hạng 100 cửa hàng tính toán chính xác 100%, không bịa đặt số liệu (2.0 điểm).
- Tiêu chí 3: Giá trị phân tích so sánh giữa các khu vực địa lý (2.5 điểm)
  - Nhận xét làm nổi bật được sự khác biệt về năng suất m2 sàn giữa các quận (1.5 điểm).
  - Văn phong quản trị súc tích, định dạng Markdown chuẩn mực (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

# Bài tập về nhà: Vận hành chuỗi 4 Custom Skills liên hoàn để xuất bản Báo cáo Quản trị Hiệu suất Bán lẻ 100 Cửa hàng WinMart+ TP.HCM

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S07_BTVN_M5_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 07 - Thực hành xây dựng Sales Data Analytics Agent
- **Mức độ:** Mức 5: Đóng gói toàn diện (Toàn diện) - Bloom Level 5-6
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Ban Điều hành WinCommerce chuẩn bị họp chiến lược quý để phê duyệt kế hoạch mở rộng và tái cơ cấu mạng lưới bán lẻ tại khu vực phía Nam. Báo cáo Quản trị Hiệu suất Bán lẻ của 100 cửa hàng WinMart+ TP.HCM là tài liệu then chốt làm cơ sở phân bổ vốn đầu tư.

## 3. Tình huống
Bạn hãy xây dựng và điều phối một Sales Data Analytics Agent toàn diện trên Google Antigravity, kết hợp chuỗi liên hoàn 4 Custom Skills (`data_cleaning` -> `kpi_calculator` -> `insight_generation` -> `report_generation`). Agent xử lý toàn bộ dữ liệu POS và tự động xuất bản Báo cáo Quản trị Cấp cao hoàn chỉnh.

## 4. Dữ liệu / Thông tin đầu vào
Toàn bộ tệp dữ liệu giao dịch POS và thông tin cửa hàng `datasets/winmart_hcm_sales_sample.csv`, `datasets/winmart_hcm_stores.csv`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Tích hợp chuỗi liên hoàn 4 Custom Skills trên Google Antigravity:** Thiết lập luồng trao đổi dữ liệu tự động giữa 4 kỹ năng đảm bảo đầu ra của kỹ năng trước là đầu vào chuẩn của kỹ năng sau.
- **Nhiệm vụ 2: Vận hành Agent phân tích toàn diện mạng lưới 100 cửa hàng WinMart+ TP.HCM:** Ra lệnh cho Agent xử lý dữ liệu từ làm sạch, tính toán bộ chỉ số KPI, bóc tách nguyên nhân và thực hiện đối soát kép.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Báo cáo Quản trị Cấp cao:** Trích xuất bản báo cáo hoàn chỉnh với đầy đủ các bảng chỉ số chiến lược và đề xuất phân bổ vốn tái cơ cấu.
- **Nhiệm vụ 4: Đóng gói toàn bộ dự án Agent phục vụ bàn giao và tái sử dụng:** Tập hợp mã nguồn, các tệp `SKILL.md` và tài liệu hướng dẫn vận hành vào cấu trúc thư mục chuẩn.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Quản trị Hiệu suất Bán lẻ 100 Cửa hàng WinMart+ TP.HCM Hoàn chỉnh (`winmart_hcm_executive_sales_report.md`) do chính AI Agent xuất bản.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt điều hành cấp cao: Tổng quan sức khỏe tài chính chuỗi WinMart+ TP.HCM, tổng GMV, AOV và biên lợi nhuận gộp toàn vùng.
  2. Bảng Dashboard chỉ số kinh doanh 100 cửa hàng (Doanh thu, Tăng trưởng, Doanh thu/m2 sàn, Tỷ lệ hao hụt).
  3. Phân tầng hiệu suất và so sánh địa lý: Đánh giá chi tiết nhóm 10 cửa hàng dẫn đầu vs nhóm 10 cửa hàng đội sổ; tương quan giữa diện tích mặt bằng và doanh số.
  4. Chẩn đoán rủi ro và Điểm nghẽn vận hành: Phân tích nguyên nhân tỷ lệ hao hụt cao tại một số cửa hàng vùng ven.
  5. Kế hoạch hành động chiến lược: Lộ trình 4 giải pháp nâng cấp danh mục sản phẩm, cải tạo điểm bán kém hiệu quả và kế hoạch mở rộng mạng lưới quý tới.
- **Tệp cấu hình đính kèm:** Toàn bộ thư mục dự án AI Agent gồm 4 Custom Skills và Nhật ký thực thi (`agent_execution_trace.log`).
- **Dung lượng tệp kết quả:** 1.000 - 1.200 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Kiến trúc Agent và chuỗi liên hoàn 4 Custom Skills vận hành hoàn hảo (3.0 điểm)
  - Cả 4 Custom Skills được đóng gói chuẩn mực, kết nối mượt mà không lỗi gián đoạn luồng (1.5 điểm).
  - Cơ chế Kiểm chứng kép bảo đảm tính toàn vẹn dữ liệu 100% từ giao dịch thô đến báo cáo (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Quản trị do AI Agent xuất bản (4.5 điểm)
  - Báo cáo đáp ứng hoàn hảo 5 khối cấu trúc chuẩn mực, văn phong quản trị sắc bén, chuyên nghiệp (2.5 điểm).
  - Bảng chỉ số kinh doanh 100 cửa hàng tính toán chính xác 100%, trực quan và khoa học (2.0 điểm).
- Tiêu chí 3: Giá trị chiến lược của các giải pháp tái cơ cấu mạng lưới (2.5 điểm)
  - Kế hoạch hành động 4 giải pháp có tính đột phá cao, giải quyết trọn vẹn điểm nghẽn bán lẻ (1.5 điểm).
  - Định dạng Markdown xuất sắc, hồ sơ đóng gói đầy đủ, sẵn sàng trình Hội đồng Quản trị (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

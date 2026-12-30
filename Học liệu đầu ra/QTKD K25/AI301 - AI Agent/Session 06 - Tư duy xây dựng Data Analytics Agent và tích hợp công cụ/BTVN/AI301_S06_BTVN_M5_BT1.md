# Bài tập về nhà: Xây dựng và vận hành Data Analytics Agent tự chủ toàn diện xuất bản Báo cáo Quản trị Bán hàng WinCommerce

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S06_BTVN_M5_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 06 - Tư duy xây dựng Data Analytics Agent và tích hợp công cụ
- **Mức độ:** Mức 5: Đóng gói toàn diện (Toàn diện) - Bloom Level 5-6
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Ban Lãnh đạo Tập đoàn Masan yêu cầu Phòng Phân tích Dữ liệu Bán lẻ xây dựng một hệ sinh thái AI Agent có khả năng tự động hóa 100% quy trình sản xuất Báo cáo Quản trị Hiệu suất Bán hàng định kỳ hàng tuần. Báo cáo này phải đủ độ sâu sắc và chuẩn xác để trình trực tiếp cho Tổng Giám đốc ra quyết định điều hành.

## 3. Tình huống
Bạn hãy trực tiếp xây dựng, tích hợp và vận hành một Sales Data Analytics Agent tự chủ hoàn chỉnh trên Google Antigravity. Agent phải thực thi khép kín chu trình 5 bước: Nạp dữ liệu -> Làm sạch & Đối soát -> Tính toán chỉ số tài chính KPI -> Bóc tách nguyên nhân & Rủi ro -> Tự động xuất bản Báo cáo Quản trị Hoàn Chỉnh.

## 4. Dữ liệu / Thông tin đầu vào
Toàn bộ tệp dữ liệu bán lẻ `datasets/winmart_weekly_sales.csv` và từ điển dữ liệu chuẩn `datasets/DATA_DICTIONARY.md`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết kế kiến trúc tổng thể và cấu hình Agent Core trên Google Antigravity:** Định nghĩa mục tiêu cấp cao, tích hợp các công cụ phân tích dữ liệu, làm sạch và kiểm toán an toàn chỉ đọc.
- **Nhiệm vụ 2: Vận hành chu trình phân tích tự chủ trên toàn bộ tập dữ liệu chuỗi:** Ra lệnh cho Agent thực thi chu trình 5 bước, tự động phát hiện các ngoại lai và tính toán bộ chỉ số tài chính.
- **Nhiệm vụ 3: Yêu cầu Agent bóc tách Insight và đánh giá rủi ro hao hụt hàng hóa:** Agent phân tích đa chiều theo mô hình siêu thị, địa bàn tỉnh thành và đối chiếu với điểm hài lòng khách hàng.
- **Nhiệm vụ 4: Xuất bản và đóng gói Báo cáo Quản trị Bán hàng Toàn chuỗi Hoàn chỉnh:** Tự động trích xuất tệp báo cáo quản trị cấp cao với đầy đủ 5 khối nội dung chiến lược sẵn sàng trình Tổng Giám đốc.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Quản trị Hiệu suất Bán hàng Toàn chuỗi WinCommerce Hoàn chỉnh (`winmart_master_sales_analytics_report.md`) do chính AI Agent xuất bản.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt điều hành cấp cao (Executive Summary): Doanh thu toàn chuỗi, tỷ suất lợi nhuận gộp, điểm hài lòng khách hàng và thông điệp chỉ đạo then chốt.
  2. Bảng Dashboard chỉ số kinh doanh toàn diện: Tổng hợp GMV, AOV, Gross Margin Rate, Net Profit và Shrinkage Loss theo từng cửa hàng.
  3. Bóc tách nguyên nhân và phân tầng hiệu suất: So sánh hiệu quả giữa Hà Nội và TP.HCM; đối chiếu mô hình Supermarket với WinMart+.
  4. Báo cáo đánh giá rủi ro: Nhận diện các điểm bán có tỷ lệ thất thoát hàng hóa cao và điểm hài lòng khách hàng dưới 4.5.
  5. Kế hoạch hành động chiến lược: Lộ trình 4 giải pháp tối ưu hóa danh mục sản phẩm, cải thiện tỷ lệ chuyển đổi và cắt giảm chi phí vận hành.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình Agent hoàn chỉnh (`agent_master_blueprint.md`) và Nhật ký thực thi của Agent (`execution_trace.log`).
- **Dung lượng tệp kết quả:** 1.000 - 1.200 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Kiến trúc Agent hoàn chỉnh và năng lực tự chủ chu trình 5 bước (3.0 điểm)
  - Cấu hình Agent thể hiện sự kết hợp chặt chẽ giữa System Prompt, công cụ tính toán và an toàn chỉ đọc (1.5 điểm).
  - Chu trình 5 bước vận hành thông suốt trên Google Antigravity, có nhật ký thực thi minh bạch (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Quản trị do AI Agent xuất bản (4.5 điểm)
  - Báo cáo đáp ứng hoàn hảo 5 khối cấu trúc chiến lược, văn phong quản trị sắc bén, chuyên nghiệp (2.5 điểm).
  - Toàn bộ số liệu tài chính, chỉ số KPI và ma trận đối soát chính xác 100%, không phát sinh ảo tưởng số liệu (2.0 điểm).
- Tiêu chí 3: Giá trị chiến lược của các kiến nghị kinh doanh (2.5 điểm)
  - Lộ trình 4 giải pháp hành động có tính đột phá và khả năng ứng dụng thực tế cao cho chuỗi bán lẻ (1.5 điểm).
  - Định dạng Markdown xuất sắc, bảng biểu trực quan, sẵn sàng trình Ban Điều hành (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

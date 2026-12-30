# Bài tập về nhà: Xây dựng AI Agent truy vấn và trích xuất dữ liệu doanh số chuỗi cửa hàng WinMart theo khu vực

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S06_BTVN_M1_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 06 - Tư duy xây dựng Data Analytics Agent và tích hợp công cụ
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce quản lý mạng lưới bán lẻ gồm hơn 3.600 siêu thị WinMart và siêu thị mini WinMart+ trên toàn quốc. Ban Giám đốc cần có một công cụ AI tự động giúp truy vấn nhanh dữ liệu bán hàng tuần để phục vụ cuộc họp giao ban đầu tuần.

## 3. Tình huống
Bạn được giao nhiệm vụ trực tiếp thiết lập cấu hình và vận hành một Data Analytics Agent trên Google Antigravity. Agent có nhiệm vụ đọc tập dữ liệu bán hàng tuần, lọc ra dữ liệu của 2 khu vực trọng điểm là Hà Nội và TP.HCM, sau đó tự động lập bảng tổng hợp doanh số và xác định top 5 cửa hàng dẫn đầu.

## 4. Dữ liệu / Thông tin đầu vào
Tập dữ liệu bán hàng tuần đóng gói tại thư mục `datasets/winmart_weekly_sales.csv` và tài liệu giải thích các trường thông tin `datasets/DATA_DICTIONARY.md`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập System Prompt và đặc tả công cụ cho Agent:** Định nghĩa mục tiêu, vai trò Chuyên viên Phân tích Bán lẻ và khai báo công cụ tra cứu dữ liệu `query_store_sales` trên Google Antigravity.
- **Nhiệm vụ 2: Ra lệnh cho Agent thực thi truy vấn và kiểm chứng số liệu:** Nhập câu lệnh yêu cầu Agent truy vấn dữ liệu tuần 1 của chuỗi, lọc các cửa hàng tại Hà Nội và TP.HCM, đối soát tính toàn vẹn của số liệu.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản báo cáo tổng hợp:** Kích hoạt Agent trích xuất kết quả và đóng gói thành tệp báo cáo Markdown hoàn chỉnh có cấu trúc chuẩn mực theo yêu cầu.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Trích xuất Doanh số & Tồn kho (`winmart_store_sales_summary.md`) do chính AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt kết quả truy vấn (Tổng số cửa hàng đã quét, phạm vi thời gian, tổng GMV ghi nhận).
  2. Bảng số liệu tổng hợp doanh thu và lợi nhuận phân loại theo 2 khu vực Hà Nội và TP.HCM.
  3. Danh sách Top 5 cửa hàng có doanh thu cao nhất kèm tỷ suất lợi nhuận ròng.
  4. Xác nhận đối soát: Cam kết số liệu trích xuất khớp 100% với tệp dữ liệu gốc.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình Agent (`agent_prompt_config.md`) chứa System Prompt và khai báo công cụ.
- **Dung lượng tệp kết quả:** 450 - 600 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết lập cấu hình System Prompt và công cụ tra cứu chuẩn mực (3.5 điểm)
  - System Prompt định nghĩa rõ vai trò, mục tiêu và phạm vi truy vấn dữ liệu bán lẻ (2.0 điểm).
  - Khai báo công cụ tra cứu dữ liệu đầy đủ các tham số định lượng (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp báo cáo do AI Agent xuất bản (4.0 điểm)
  - Báo cáo có đủ 4 phần cấu trúc chuẩn, trình bày mạch lạc và số liệu chính xác 100% (2.5 điểm).
  - Trích xuất đúng Top 5 cửa hàng dẫn đầu và phân loại chuẩn xác 2 khu vực (1.5 điểm).
- Tiêu chí 3: Quy trình kiểm chứng và đối soát dữ liệu (2.5 điểm)
  - Có phần đối soát tính toàn vẹn số liệu minh bạch, không bịa đặt thông tin (1.5 điểm).
  - Nhận xét súc tích, làm nổi bật được giá trị kinh doanh của việc dùng Agent (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

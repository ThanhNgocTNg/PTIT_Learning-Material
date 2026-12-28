# Bài tập về nhà: Xây dựng Agent Blueprint (GIWO) và cấu hình Agent Core cho sản phẩm MVP

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S09_BTVN_M1_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 09 - Thực hành xây dựng Business AI Agent MVP
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Một sản phẩm khả dụng tối thiểu (MVP) thành công của AI Agent đòi hỏi phải xuất phát từ một bài toán kinh doanh rõ ràng, có phạm vi ranh giới cụ thể và định nghĩa chuẩn mực về đầu vào cũng như kết quả đầu ra, tránh tình trạng phát triển dàn trải không tạo ra giá trị nghiệp vụ.

## 3. Tình huống
Bạn hãy lựa chọn 01 bài toán nghiệp vụ cụ thể (Sales Outreach, Phân tích dữ liệu bán lẻ hoặc Chăm sóc khách hàng đa kênh) và xây dựng bản Agent Blueprint theo mô hình GIWO (Goal, Input, Workflow, Output). Nạp Blueprint vào Agent trên Google Antigravity và yêu cầu Agent tự động xuất bản Bản Đặc tả Kiến trúc Nghiệp vụ MVP.

## 4. Dữ liệu / Thông tin đầu vào
Bộ dữ liệu kiểm thử tương ứng tại thư mục `datasets/` (`mvp_test_retail_transactions.csv`, `mvp_test_sales_leads.csv` hoặc `mvp_test_support_tickets.csv`).

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Lựa chọn bài toán và thiết lập Agent Blueprint (GIWO):** Định nghĩa rõ mục tiêu nghiệp vụ đo lường được, chân dung Agent, cấu trúc dữ liệu đầu vào và các tiêu chuẩn nghiệm thu đầu ra.
- **Nhiệm vụ 2: Cấu hình Agent Core trên Google Antigravity và nạp dữ liệu kiểm thử:** Thiết lập System Prompt cho Agent, nạp tệp dữ liệu tương ứng và cài đặt các nguyên tắc vận hành an toàn.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Bản Đặc tả Kiến trúc Nghiệp vụ:** Ra lệnh cho Agent tự phản biện bản thiết kế và xuất bản bản đặc tả hoàn chỉnh sẵn sàng cho việc phát triển các Custom Skills.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Đặc tả Kiến trúc & Kế hoạch Vận hành Nghiệp vụ Agent MVP (`mvp_agent_blueprint_specification.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tuyên ngôn Mục tiêu Nghiệp vụ (Goal): Đau đớn của doanh nghiệp và chỉ số đo lường thành công (KPI) của Agent.
  2. Đặc tả Dữ liệu Đầu vào (Input Contract): Danh mục các trường thông tin trong tệp CSV kiểm thử và yêu cầu chất lượng dữ liệu.
  3. Sơ đồ Quy trình Vận hành (Workflow): Mô tả chuỗi thực thi liên hoàn từ tiếp nhận yêu cầu đến xuất bản kết quả.
  4. Tiêu chuẩn Sản phẩm Nghiệp vụ Đầu ra (Output Standard): Cấu trúc tệp báo cáo hoặc sản phẩm dịch vụ mà Agent cam kết tạo ra.
- **Tệp cấu hình đính kèm:** 01 Tệp `BLUEPRINT.md` chuẩn mực nạp trong thư mục gốc của Agent.
- **Dung lượng tệp kết quả:** 450 - 600 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế Agent Blueprint chuẩn mực theo mô hình GIWO (3.5 điểm)
  - Mục tiêu bài toán kinh doanh rõ ràng, đo lường được bằng chỉ số cụ thể (2.0 điểm).
  - Phân định rành mạch giữa phạm vi giải quyết của Agent và giới hạn nghiệp vụ (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Đặc tả do AI Agent xuất bản (4.0 điểm)
  - Bản đặc tả có đủ 4 phần cấu trúc chuẩn, văn phong kỹ thuật và kinh doanh sắc bén (2.5 điểm).
  - Đặc tả dữ liệu đầu vào và tiêu chuẩn đầu ra logic, tương thích 100% với tệp CSV mẫu (1.5 điểm).
- Tiêu chí 3: Tính khả thi của quy trình vận hành đề xuất (2.5 điểm)
  - Quy trình thực thi có tính ứng dụng cao, sẵn sàng cho việc đóng gói các kỹ năng (1.5 điểm).
  - Định dạng Markdown chuẩn mực, trình bày khoa học (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

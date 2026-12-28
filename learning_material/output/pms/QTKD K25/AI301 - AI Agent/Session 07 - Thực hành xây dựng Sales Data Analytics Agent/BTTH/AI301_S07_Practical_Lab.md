# AI301_S07: Bài tập thực hành - Xây dựng Sales Data Analytics Agent trên Google Antigravity (Practical Lab 180 phút)

## 1. Thông tin chung
- **Học phần:** AI301 - AI Agent
- **Session:** Session 07 - Thực hành xây dựng Sales Data Analytics Agent
- **Thời lượng:** 180 phút thực hành chuyên sâu tại phòng máy
- **Môi trường triển khai:** Google Antigravity (Data Analytics Workspace, Môi trường phân tích dữ liệu & Trình hiển thị báo cáo Markdown)
- **Hình thức thực hiện:** Nhóm 2 sinh viên (hoặc làm việc độc lập)

---

## 2. Bối cảnh nghiệp vụ
Tại Tập đoàn Bán lẻ WinCommerce, ban giám đốc chuỗi siêu thị WinMart đang cần phân tích hiệu suất kinh doanh của 100 cửa hàng tiện lợi WinMart+ tại khu vực TP. Hồ Chí Minh trong tháng vừa qua. Dữ liệu bán lẻ phát sinh hàng ngày rất lớn và thường xuyên gặp các lỗi: dữ liệu bị khuyết mã cửa hàng, giá trị đơn hàng bị ghi nhận âm do trả hàng, hoặc múi giờ bị lệch.

Nhiệm vụ của nhóm bạn: **Trực tiếp xây dựng một Sales Data Analytics Agent tự chủ trên Google Antigravity** tích hợp đầy đủ bộ 4 kỹ năng chuyên sâu:
1. `data_cleaning`: Tự động làm sạch dữ liệu, xử lý missing values và loại bỏ ngoại lai.
2. `kpi_calculation`: Sử dụng công cụ tính toán các chỉ số kinh doanh then chốt (GMV, AOV, Gross Margin, Sales per Sqm).
3. `insight_generation`: Phát hiện tương quan, nhận diện nhóm cửa hàng có hiệu suất kém và phân tích nguyên nhân gốc rễ.
4. `report_generation`: Xuất bản Báo cáo Quản trị Hiệu suất Bán hàng định dạng Markdown chuyên nghiệp kèm đề xuất cải thiện doanh thu.

---

## 3. Mục tiêu thực hành & Yêu cầu sản phẩm bàn giao
- **Mục tiêu kỹ thuật:** Xây dựng quy trình phân tích khép kín gồm 4 Custom Skills hoạt động ổn định trên Google Antigravity.
- **Yêu cầu kiểm chứng số liệu:** AI Agent bắt buộc phải có cơ chế **Kiểm chứng kép (Dual Verification)** và các lệnh khẳng định (**Assertions**) để đảm bảo 100% số liệu trong báo cáo khớp tuyệt đối với dữ liệu thô sau làm sạch.
- **Sản phẩm nộp (Kết quả trả ra của Agent):** 
  - **Tệp Báo cáo Phân tích Hiệu suất Bán hàng 100 Cửa hàng WinMart+ TP.HCM (`AI301_S07_Sales_Analytics_Report.md`) do chính AI Agent xuất bản**, có đầy đủ cấu trúc:
    1. Tóm tắt điều hành (Executive Summary): Tổng quan doanh số toàn khu vực, tỷ suất lợi nhuận trung bình và đánh giá sức khỏe mạng lưới.
    2. Bảng xếp hạng KPI 100 cửa hàng (GMV, AOV, Gross Margin, Doanh thu/m2 sàn).
    3. Phân tích nguyên nhân gốc rễ của Top 10 cửa hàng có hiệu suất thấp nhất (vị trí, diện tích sàn, thời gian vận hành).
    4. Kế hoạch hành động và Đề xuất giải pháp tăng trưởng doanh số cho chuỗi.
  - **Thư mục dự án AI Agent trên Google Antigravity** bao gồm bộ 4 Custom Skills hoạt động hoàn chỉnh.

---

## 4. Dữ liệu đầu vào

Bộ dữ liệu giao dịch bán lẻ thực hành được đóng gói sẵn tại thư mục `datasets/`:
- **Tệp dữ liệu giao dịch POS:** `datasets/winmart_hcm_sales_sample.csv`
- **Danh sách thông tin siêu thị:** `datasets/winmart_hcm_stores.csv`
- **Từ điển dữ liệu & Công thức chỉ số KPI:** `datasets/DATA_DICTIONARY.md`

---

## 5. Hướng Dẫn Thực Hành Chi Tiết (180 Phút)

### Giai đoạn 1: Thiết kế Kiến trúc và Khởi tạo Dự án Agent (30 Phút)
- Khởi tạo thư mục dự án trên Google Antigravity.
- Xây dựng bản đặc tả Agent Blueprint (`BLUEPRINT.md`) theo mô hình GIWO (Goal, Input, Workflow, Output).
- Tạo cấu trúc thư mục chứa các Custom Skills (`skills/data_cleaning/`, `skills/kpi_calculation/`, `skills/insight_generation/`, `skills/report_generation/`).

### Giai đoạn 2: Phát triển và Kiểm thử Kỹ năng Làm sạch & Tính toán KPI (50 Phút)
- Xây dựng Skill `data_cleaning`: Thiết lập kịch bản làm sạch dữ liệu POS, loại bỏ các dòng có giá trị âm hoặc mã cửa hàng không tồn tại.
- Xây dựng Skill `kpi_calculation`: Tích hợp công cụ tính toán các chỉ số GMV, AOV, Gross Margin và Doanh thu trên mỗi mét vuông sàn.
- Thiết lập quy tắc kiểm tra tính hợp lý (Sanity Checks) để chặn đứng mọi sai sót toán học.

### Giai đoạn 3: Phát triển Kỹ năng Bóc tách Tri thức & Xuất Báo cáo (50 Phút)
- Xây dựng Skill `insight_generation`: Ra lệnh cho Agent phân tích tương quan giữa diện tích sàn và doanh thu; phát hiện các điểm nghẽn tại 10 cửa hàng có hiệu suất kém nhất.
- Xây dựng Skill `report_generation`: Thiết lập cấu trúc khuôn mẫu báo cáo Markdown quản trị chuẩn mực.

### Giai đoạn 4: Vận hành Toàn diện và Kiểm chứng Đầu ra (50 Phút)
- Ra lệnh cho Agent chạy toàn bộ luồng công việc từ đầu đến cuối trên tập dữ liệu 100 cửa hàng.
- Rà soát bản báo cáo do Agent tạo ra, đối chiếu số liệu và đóng gói sản phẩm nộp LMS.

---

## 6. Sản phẩm Bàn giao & Tiêu chí Đánh giá
Sinh viên nộp sản phẩm hoàn chỉnh bao gồm:
1. **Tệp Báo cáo Quản trị Hiệu suất Bán hàng (`AI301_S07_Sales_Analytics_Report.md`) do AI Agent xuất ra** với cấu trúc 4 phần chuẩn mực, số liệu chính xác 100%.
2. **Thư mục mã nguồn và cấu hình AI Agent** với đầy đủ 4 thư mục Custom Skills hoạt động độc lập và liên hoàn.

---

## 7. Tiêu Chí Đánh Giá Thực Hành (Rubric Chấm Điểm - Thang 10)
- Tiêu chí 1: Cấu trúc thư mục dự án và 4 Custom Skills chuẩn mực, logic xử lý rõ ràng (3.0 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo do AI Agent xuất bản (4.0 điểm):
  - Bảng chỉ số KPI đầy đủ, tính toán chính xác 100%, không bịa đặt số liệu (2.0 điểm).
  - Cấu trúc báo cáo chuyên nghiệp, mạch lạc, sẵn sàng trình Ban Giám đốc (2.0 điểm).
- Tiêu chí 3: Chất lượng Insight phân tích nguyên nhân và tính khả thi của giải pháp đề xuất (3.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

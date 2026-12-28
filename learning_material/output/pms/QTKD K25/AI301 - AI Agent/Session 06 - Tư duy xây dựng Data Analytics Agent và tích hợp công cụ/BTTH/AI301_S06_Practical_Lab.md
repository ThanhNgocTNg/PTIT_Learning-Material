# AI301_S06: Bài tập thực hành - Xây dựng Data Analytics Agent Tự Động Hóa Báo Cáo Hiệu Suất Bán Hàng Tuần trên Google Antigravity (Practical Lab 45 phút)

## 1. Thông tin chung
- **Học phần:** AI301 - AI Agent
- **Session:** Session 06 - Tư duy xây dựng Data Analytics Agent và tích hợp công cụ
- **Thời lượng:** 45 phút thực hành trên lớp
- **Công cụ triển khai:** Google Antigravity (Data Analytics Tools & Code Execution Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ
Tại hệ thống chuỗi siêu thị WinMart (Tập đoàn Masan), mỗi sáng thứ Hai ban giám đốc cần có báo cáo tổng kết hiệu suất bán hàng tuần (Sales Performance Report) của 5 ngành hàng trọng điểm: Rau củ quả, Thực phẩm tươi sống, Thực phẩm chế biến, Đồ uống và Hóa mỹ phẩm. 

Báo cáo quản trị bắt buộc phải chỉ ra:
1. Tổng doanh thu (GMV) và tỷ lệ tăng trưởng so với tuần trước.
2. Tỷ suất lợi nhuận gộp (Gross Margin Rate) thực tế theo từng ngành hàng.
3. Top 3 sản phẩm có lượng tồn kho nguy cơ hết hạn sử dụng (Dưới 7 ngày) nhưng tốc độ bán hàng bị chậm lại.
4. Đề xuất chương trình khuyến mãi giải phóng hàng tồn kho kèm dự báo tác động biên lợi nhuận.

Sinh viên trực tiếp xây dựng và cấu hình **Sales Data Analytics Agent** trên nền tảng **Google Antigravity**, kết nối bộ dữ liệu bán hàng thực tế và thiết lập chu trình tự chủ 5 bước (Data Input -> Cleaning -> Analysis -> Insight -> Report) để tự động xuất bản báo cáo quản trị hoàn chỉnh.

---

## 3. Mục tiêu thực hành & Yêu cầu sản phẩm bàn giao
- **Mục tiêu kỹ thuật:** Xây dựng và vận hành Data Analytics Agent tự chủ trên Google Antigravity có khả năng gọi công cụ tính toán số học chính xác trong môi trường cô lập an toàn (Sandbox).
- **Yêu cầu phân tích:** Agent tự động đọc tệp dữ liệu, làm sạch lỗi ngoại lai, tính toán 4 chỉ số tài chính bán lẻ cốt lõi và phát hiện rủi ro cận hạn sử dụng.
- **Sản phẩm nộp (Kết quả trả ra của Agent):** 
  - **Tệp Báo cáo Quản trị Hiệu suất Bán hàng Tuần hoàn chỉnh (`AI301_S06_Sales_Performance_Report.md`) do chính AI Agent xuất bản**, có đầy đủ 4 phần cấu trúc:
    1. Tóm tắt điều hành (Executive Summary): GMV toàn chuỗi, biên lợi nhuận ròng, đánh giá chung.
    2. Bảng phân tích hiệu suất theo 5 ngành hàng (GMV, Gross Margin Rate, Tỷ lệ hao hụt).
    3. Cảnh báo Top 3 mặt hàng có nguy cơ cận hạn sử dụng nhưng tốc độ bán hàng chậm.
    4. Đề xuất chương trình khuyến mãi giải phóng tồn kho kèm dự báo tác động biên lợi nhuận.
  - **Tệp cấu hình Agent (`AGENT_CONFIG.md`)**: Khai báo System Prompt, mục tiêu Agent, danh mục công cụ sử dụng và các quy tắc kiểm tra tính hợp lý (Sanity Checks).

---

## 4. Dữ liệu đầu vào

Bộ dữ liệu bán hàng chuỗi siêu thị phục vụ phân tích được đóng gói sẵn tại thư mục `datasets/`:
- **Tệp dữ liệu doanh số theo tuần:** `datasets/winmart_weekly_sales.csv`
- **Từ điển dữ liệu & Quy tắc kiểm tra:** `datasets/DATA_DICTIONARY.md`

---

## 5. Hướng dẫn thực hành chi tiết (45 Phút)

### Bước 1: Thiết lập cấu hình Agent trên Google Antigravity (10 Phút)
- Khởi tạo Agent mới với vai trò Chuyên viên Phân tích Dữ liệu Bán lẻ Cấp cao (Senior Retail Sales Analytics Agent).
- Định nghĩa System Prompt tuân thủ nghiêm ngặt nguyên tắc: Mọi phép tính số học phải gọi công cụ tính toán tự động, không tính nhẩm bằng mô hình ngôn ngữ.
- Khai báo giao thức kết nối dữ liệu chỉ đọc (Read-only) trỏ vào tệp `datasets/winmart_weekly_sales.csv`.

### Bước 2: Nạp công cụ tính toán và thiết lập quy tắc kiểm tra (10 Phút)
- Tích hợp công cụ tính toán chỉ số kinh doanh và kiểm chứng dữ liệu.
- Thiết lập quy tắc kiểm tra tính hợp lý (Sanity Checks): Biên lợi nhuận gộp phải nằm trong khoảng từ 0% đến 100%, doanh thu không được âm, và tỷ lệ hao hụt không vượt trần cho phép.

### Bước 3: Ra lệnh cho Agent chạy chu trình phân tích tự chủ (15 Phút)
- Gửi yêu cầu phân tích dữ liệu tuần cho Agent:
  `"Hãy phân tích tệp dữ liệu datasets/winmart_weekly_sales.csv, làm sạch các dòng lỗi, tính toán GMV, Gross Margin và tỷ lệ hao hụt cho 5 ngành hàng; sau đó nhận diện các sản phẩm rủi ro tồn kho và xuất bản bản báo cáo quản trị đầy đủ."`
- Quan sát quy trình Agent tự động làm sạch dữ liệu, thực thi công cụ tính toán trong Sandbox và tổng hợp tri thức.

### Bước 4: Kiểm chứng kết quả và xuất bản báo cáo (10 Phút)
- Kiểm tra tính toàn vẹn của số liệu do Agent trích xuất so với dữ liệu gốc.
- Lưu trữ bản báo cáo Markdown do Agent xuất bản và kiểm tra đủ 4 khối nội dung theo chuẩn quy định.

---

## 6. Sản phẩm Bàn giao & Tiêu chí Đánh giá
Sinh viên nộp 01 gói sản phẩm bao gồm:
1. **Tệp Báo cáo Quản trị Hiệu suất Bán hàng Tuần (`AI301_S06_Sales_Performance_Report.md`) do AI Agent xuất ra** với đầy đủ cấu trúc và số liệu chính xác 100%.
2. **Tệp cấu hình Agent (`AGENT_CONFIG.md`)** thể hiện rõ thiết kế System Prompt và tích hợp công cụ.
3. **Nhận xét ngắn gọn (01 đoạn văn cuối file):** Đánh giá độ tin cậy và tốc độ xử lý của Agent so với phương pháp tính toán thủ công trên Excel.

---

## 7. Tiêu chí đánh giá sản phẩm (Rubric Chấm Điểm - Thang 10)
- Tiêu chí 1: Thiết lập cấu hình Agent và System Prompt chuẩn mực, tích hợp công cụ tính toán chính xác (3.0 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Quản trị do Agent xuất ra (4.0 điểm):
  - Đầy đủ 4 phần cấu trúc chuẩn (Tóm tắt điều hành, Bảng số liệu 5 ngành hàng, Cảnh báo rủi ro, Đề xuất khuyến mãi) (2.0 điểm).
  - Số liệu GMV, Gross Margin, Tỷ lệ hao hụt chính xác 100%, không bịa đặt số liệu (2.0 điểm).
- Tiêu chí 3: Tính thực tiễn của Insight và đề xuất giải pháp khuyến mãi có căn cứ định lượng (3.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

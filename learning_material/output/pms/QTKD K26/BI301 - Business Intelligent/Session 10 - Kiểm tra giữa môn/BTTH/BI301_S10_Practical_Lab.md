# BÀI THỰC HÀNH: SESSION 10: KIỂM TRA GIỮA MÔN
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Tập đoàn Bán lẻ & Dịch vụ Tiêu dùng Đa ngành  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Tập đoàn Bán lẻ & Dịch vụ Tiêu dùng Đa ngành bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Học viên đóng vai trò là Trưởng nhóm Phân tích BI (Lead BI Specialist) độc lập thực hiện bài kiểm tra tình huống thực hành tích hợp trong thời lượng 120 phút. Bài thi đánh giá toàn diện các chuẩn đầu ra từ Session 01 đến Session 09 thông qua một hồ sơ dữ liệu kinh doanh thực tế gồm 3 bảng liên kết (Bảng Giao Dịch Bán Hàng, Bảng Khách Hàng, Bảng Kế Hoạch Target). Bạn cần hoàn thành từ khâu tiếp nhận bài toán, rà soát chất lượng dữ liệu, xây dựng cây chỉ số KPI, phân tích đa chiều đến chẩn đoán nguyên nhân gốc rễ và đưa ra kiến nghị quản trị sắc bén.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Tập đoàn Bán lẻ & Dịch vụ Tiêu dùng Đa ngành để phục vụ phiên thực hành:

| Mã Đơn | Ngày | Mã KH | Nhóm Hàng | Doanh Số Thực Tế (Triệu) | Doanh Số Target (Triệu) | Chi Phí Vốn COGS (Triệu) | Lỗi Dữ Liệu Phát Hiện |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MID-001 | 2024-06-01 | CUST-101 | Thực Phẩm & Đồ Uống | 12.5 | 10.0 | 7.5 | - |
| MID-002 | 2024-06-01 | CUST-102 | Hàng Tiêu Dùng Nhanh | 8.2 | 9.0 | 5.8 | - |
| MID-003 | 2024-06-02 | NULL | Đồ Gia Dụng | 15.0 | 14.0 | 9.0 | Missing Customer ID |
| MID-004 | 2024-06-02 | CUST-104 | Hàng Tiêu Dùng Nhanh | 7.8 | 8.5 | 5.2 | - |
| MID-005 | 2024-06-03 | CUST-105 | Thời Trang & Phụ Kiện | 22.0 | 18.0 | 11.0 | - |
| MID-006 | 2024-06-03 | CUST-102 | Hàng Tiêu Dùng Nhanh | 8.2 | 9.0 | 5.8 | Duplicate Record |
| MID-007 | 2024-06-04 | CUST-107 | Đồ Gia Dụng | -5.0 | 12.0 | 3.0 | Invalid Negative Value |
| MID-008 | 2024-06-04 | CUST-108 | Thời Trang & Phụ Kiện | 120.0 | 20.0 | 60.0 | Extreme Outlier Record |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Phần A (25 điểm) - Đóng khung bài toán & Cây chỉ số: Phân tích 5W1H và thiết lập sơ đồ KPI Tree 3 tầng bóc tách lợi nhuận gộp toàn chuỗi.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Phần B (25 điểm) - Rà soát & Làm sạch dữ liệu: Phát hiện, xử lý các bản ghi lỗi trong bộ dữ liệu thi và hoàn thiện Bảng kiểm soát chất lượng dữ liệu.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Phần C (25 điểm) - Phân tích đa chiều OLAP: Xây dựng PivotTable tổng hợp hiệu suất doanh thu, chi phí vốn và tính toán tỷ lệ tăng trưởng, tỷ trọng đóng góp và độ lệch kế hoạch.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Phần D (25 điểm) - Chẩn đoán nguyên nhân & Đề xuất quản trị: Xây dựng cây nguyên nhân Issue Tree giải thích độ lệch lợi nhuận và đề xuất 02 giải pháp khả thi gửi Ban Giám Đốc.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Tệp bài làm tổng hợp (Excel hoàn chỉnh các sheet: KPI_Tree, Data_Cleaning, OLAP_Analysis, Root_Cause_Recommendation) nộp lên hệ thống thi cử LMS trước khi hết 120 phút.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S10_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

---

## 💯 6. TIÊU CHÍ ĐÁNH GIÁ (PRACTICAL LAB RUBRIC)

Đánh giá bài thực hành được thực hiện trên thang điểm 100 theo 4 tiêu chí trọng tâm:

### Tiêu chí 1: Xử lý và Thẩm định Dữ liệu (25 Điểm)
* **Yêu cầu chi tiết**:
  * Nhập liệu chính xác, làm sạch và xử lý triệt để các bản ghi lỗi hoặc dị biệt: 15 Điểm.
  * Thiết lập cấu trúc dữ liệu khoa học, định danh trường rõ ràng: 10 Điểm.
* **Thang điểm**:
  * *Xuất sắc (23 - 25 Điểm)*: Dữ liệu sạch 100%, không còn bản ghi lỗi, cấu trúc bảng tối ưu.
  * *Tốt (19 - 22 Điểm)*: Làm sạch cơ bản tốt, còn sót 1-2 lỗi định dạng không ảnh hưởng kết quả.
  * *Đạt (13 - 18 Điểm)*: Chưa xử lý hết các giá trị khuyết thiếu hoặc trùng lặp.
  * *Chưa đạt (Dưới 13 Điểm)*: Dữ liệu lộn xộn, tính toán trên dữ liệu lỗi.

### Tiêu chí 2: Tính toán Chỉ số & Phương pháp Phân tích (35 Điểm)
* **Yêu cầu chi tiết**:
  * Áp dụng chính xác công thức toán học và hàm phân tích dữ liệu: 20 Điểm.
  * Bóc tách đa chiều logic, liên kết chặt chẽ với mục tiêu kinh doanh: 15 Điểm.
* **Thang điểm**:
  * *Xuất sắc (32 - 35 Điểm)*: Tính toán chuẩn xác tuyệt đối, công thức chuyên nghiệp, logic phân rã sắc bén.
  * *Tốt (27 - 31 Điểm)*: Tính đúng hầu hết các chỉ số, có phân tích đa chiều hợp lý.
  * *Đạt (18 - 26 Điểm)*: Có một vài sai sót công thức nhỏ, phân tích còn đơn giản.
  * *Chưa đạt (Dưới 18 Điểm)*: Tính sai chỉ số cốt lõi, không nắm vững phương pháp phân tích.

### Tiêu chí 3: Chiều sâu Phát hiện & Đề xuất Quyết định (30 Điểm)
* **Yêu cầu chi tiết**:
  * Đưa ra các phát hiện (Findings) dựa trên bằng chứng định lượng rõ ràng: 15 Điểm.
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Tập đoàn Bán lẻ & Dịch vụ Tiêu dùng Đa ngành: 15 Điểm.
* **Thang điểm**:
  * *Xuất sắc (27 - 30 Điểm)*: Phát hiện sắc sảo, chỉ rõ nguyên nhân gốc rễ; giải pháp thực tế, tính khả thi cao.
  * *Tốt (23 - 26 Điểm)*: Phát hiện đúng bản chất; giải pháp phù hợp nhưng cần chi tiết hóa lộ trình.
  * *Đạt (15 - 22 Điểm)*: Phát hiện mang tính bề mặt (mới dừng ở quan sát); giải pháp chung chung.
  * *Chưa đạt (Dưới 15 Điểm)*: Không chỉ ra được phát hiện có ý nghĩa; giải pháp thiếu căn cứ số liệu.

### Tiêu chí 4: Kỷ luật Trình bày & Tiến độ Hoàn thành (10 Điểm)
* **Yêu cầu chi tiết**:
  * Báo cáo trình bày sạch đẹp, khoa học, định dạng chuẩn mực: 5 Điểm.
  * Hoàn thành và nộp đúng thời hạn 120 phút quy định: 5 Điểm.
* **Thang điểm**:
  * *Xuất sắc (9 - 10 Điểm)*: Trình bày chuyên nghiệp, nộp bài đúng hạn.
  * *Tốt (7 - 8 Điểm)*: Trình bày rõ ràng, nộp bài đúng hạn.
  * *Đạt (5 - 6 Điểm)*: Trình bày sơ sài hoặc nộp trễ dưới 15 phút.
  * *Chưa đạt (Dưới 5 Điểm)*: Báo cáo cẩu thả hoặc nộp trễ quá thời gian quy định.

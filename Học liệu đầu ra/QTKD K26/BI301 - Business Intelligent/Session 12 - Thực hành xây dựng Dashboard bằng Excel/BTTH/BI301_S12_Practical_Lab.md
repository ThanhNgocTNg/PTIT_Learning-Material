# BÀI THỰC HÀNH: SESSION 12: THỰC HÀNH XÂY DỰNG DASHBOARD BẰNG EXCEL
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Pharmacity Việt Nam  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Pharmacity Việt Nam bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Dựa trên bản thiết kế Wireframe đã được phê duyệt ở Session 11, bạn sẽ trực tiếp triển khai xây dựng Bảng điều khiển quản trị kinh doanh tương tác (Interactive Business Dashboard) trên phần mềm Microsoft Excel cho chuỗi nhà thuốc Pharmacity. Bạn nhận được tệp dữ liệu giao dịch 6 tháng đầu năm của 40 nhà thuốc trọng điểm tại TP.HCM và Hà Nội. Mục tiêu là tạo ra một dashboard chuyên nghiệp, tự động cập nhật khi thay đổi bộ lọc Slicer mà không cần sử dụng mã macro VBA phức tạp.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Pharmacity Việt Nam để phục vụ phiên thực hành:

| Mã Nhà Thuốc | Vùng | Tháng | Doanh Thu Thuốc Kê Đơn (Triệu) | Doanh Thu Thực Phẩm Chức Năng (Triệu) | Doanh Thu Thiết Bị Y Tế (Triệu) | Chi Phí Vận Hành (Triệu) | Lượt Khách (Lượt) |
| :--- | :--- | :--- | :--- | :--- |
| PMC-HCM01 | Quận 1 | 2024-05 | 450 | 380 | 120 | 150 | 5.200 |
| PMC-HCM02 | Quận 3 | 2024-05 | 380 | 310 | 95 | 135 | 4.600 |
| PMC-HCM03 | Bình Thạnh | 2024-05 | 520 | 410 | 140 | 165 | 6.100 |
| PMC-HN01 | Hoàn Kiếm | 2024-05 | 490 | 360 | 110 | 155 | 5.400 |
| PMC-HN02 | Cầu Giấy | 2024-05 | 560 | 440 | 160 | 175 | 6.500 |
| PMC-HCM01 | Quận 1 | 2024-06 | 480 | 395 | 130 | 152 | 5.500 |
| PMC-HCM02 | Quận 3 | 2024-06 | 410 | 325 | 105 | 138 | 4.900 |
| PMC-HN01 | Hoàn Kiếm | 2024-06 | 510 | 380 | 125 | 160 | 5.700 |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Thiết lập cấu trúc sổ tính Excel theo kiến trúc 3 tầng chuẩn mực: Sheet 1 (Raw_Data - chứa dữ liệu nguồn không can thiệp), Sheet 2 (Calculations - chứa các bảng PivotTable và công thức tính toán trung gian), Sheet 3 (Dashboard_View - chỉ chứa giao diện hiển thị).
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Tạo dựng 4 Thẻ chỉ số tổng quan (KPI Cards): Tổng Doanh Thu Toàn Chuỗi, Lợi Nhuận Gộp Ước Tính, Tổng Lượt Khách, và Giá Trị Đơn Trung Bình AOV bằng cách liên kết ô linh hoạt.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Xây dựng các biểu đồ thành phần: Biểu đồ đường thể hiện Xu hướng doanh thu qua các tháng; Biểu đồ cột chồng thể hiện Cơ cấu doanh thu theo 3 nhóm sản phẩm; Biểu đồ thanh ngang Xếp hạng Top 5 nhà thuốc có hiệu suất cao nhất.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Chèn các bộ lọc Slicer (theo Vùng, theo Tỉnh/Thành) và Timeline (theo Thời gian), cấu hình Report Connections để điều khiển đồng bộ toàn bộ các biểu đồ trên Dashboard.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Tệp bảng tính Excel (.xlsx) chứa Dashboard tương tác động hoàn chỉnh, tắt đường lưới Gridlines, bố cục tinh tế, chuẩn mực quản trị.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S12_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Pharmacity Việt Nam: 15 Điểm.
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

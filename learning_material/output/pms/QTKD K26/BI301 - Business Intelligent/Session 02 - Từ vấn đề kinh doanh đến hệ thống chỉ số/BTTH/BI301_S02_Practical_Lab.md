# BÀI THỰC HÀNH: SESSION 02: TỪ VẤN ĐỀ KINH DOANH ĐẾN HỆ THỐNG CHỈ SỐ
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Phúc Long Coffee & Tea  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Phúc Long Coffee & Tea bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Chuyên viên Phân tích Hiệu suất Kinh doanh tại Chuỗi đồ uống Phúc Long Coffee & Tea. Trong Quý 3/2024, Ban Giám đốc nhận thấy tổng doanh thu của chuỗi tại khu vực TP.HCM sụt giảm 15% so với cùng kỳ năm ngoái (đạt 85 tỷ đồng so với mục tiêu 100 tỷ đồng). Các cửa hàng trưởng báo cáo nhiều nguyên nhân khác nhau: lượng khách vãng lai giảm, khách chuyển sang đối thủ cạnh tranh, hoặc giá trị mỗi hóa đơn bị thu hẹp. Bạn được giao nhiệm vụ đóng khung bài toán kinh doanh bằng phương pháp 5W1H và xây dựng Cây chỉ số (KPI Tree) phân cấp 3 tầng để bóc tách toàn diện vấn đề doanh thu suy giảm.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Phúc Long Coffee & Tea để phục vụ phiên thực hành:

| Mã Cửa Hàng | Khu Vực | Doanh Thu Thực Tế (Triệu VNĐ) | Mục Tiêu Doanh Thu (Triệu VNĐ) | Lượt Khách (Lượt) | Giá Trị Đơn Trung Bình AOV (VNĐ) | Tỷ Lệ Khách Thân Thiết (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PL-Q01 | Quận 1 (Ngô Đức Kế) | 1.850 | 2.200 | 28.500 | 64.900 | 42% |
| PL-Q03 | Quận 3 (Lê Văn Sỹ) | 1.420 | 1.650 | 23.200 | 61.200 | 38% |
| PL-Q05 | Quận 5 (Nguyễn Trãi) | 980 | 1.200 | 18.100 | 54.100 | 31% |
| PL-Q07 | Quận 7 (Nguyễn Thị Thập) | 1.650 | 1.800 | 25.000 | 66.000 | 45% |
| PL-Q10 | Quận 10 (Sư Vạn Hạnh) | 1.350 | 1.700 | 24.500 | 55.100 | 29% |
| PL-BT | Bình Thạnh (Phan Xích Long) | 1.250 | 1.450 | 21.000 | 59.500 | 35% |
| PL-TB | Tân Bình (Cộng Hòa) | 1.100 | 1.300 | 20.000 | 55.000 | 28% |
| PL-TD | Thủ Đức (Võ Văn Ngân) | 1.550 | 1.600 | 27.200 | 57.000 | 33% |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Áp dụng khung tư duy 5W1H để phát biểu rõ ràng bài toán kinh doanh (Business Problem Statement) của chuỗi Phúc Long.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Thiết lập hệ thống 5-7 Business Questions có tính định hướng phân tích, bao phủ các khía cạnh: Lượng khách (Traffic), Giá trị đơn hàng (AOV), Tỷ lệ khách quay lại (Retention) và Hiệu quả theo khu vực.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Xây dựng Cây chỉ số KPI Tree phân cấp 3 tầng bóc tách Doanh thu = Lượt khách x Giá trị đơn hàng bình quân (AOV). Tiếp tục phân rã Lượt khách thành Khách mới và Khách quay lại; phân rã AOV thành Số lượng món trên đơn x Giá bán trung bình mỗi món.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Xác định rõ Leading Indicators (chỉ số dẫn dắt) và Lagging Indicators (chỉ số kết quả), kèm theo ngưỡng cảnh báo đỏ/vàng/xanh cho từng chỉ số.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Bản phát biểu bài toán 5W1H + Danh mục 7 câu hỏi phân tích + Sơ đồ cây chỉ số KPI Tree 3 tầng + Bảng phân loại Leading/Lagging Indicator.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S02_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Phúc Long Coffee & Tea: 15 Điểm.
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

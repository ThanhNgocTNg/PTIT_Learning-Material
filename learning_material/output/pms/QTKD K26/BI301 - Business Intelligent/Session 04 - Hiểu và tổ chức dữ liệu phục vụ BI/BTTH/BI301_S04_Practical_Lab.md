# BÀI THỰC HÀNH: SESSION 04: HIỂU VÀ TỔ CHỨC DỮ LIỆU PHỤC VỤ BI
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Coolmate D2C E-commerce  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Coolmate D2C E-commerce bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Kỹ sư Dữ liệu & Chuyên viên BI tại Thương hiệu thời trang nam trực tuyến Coolmate. Doanh nghiệp ghi nhận hơn 10.000 đơn hàng trực tuyến mỗi tuần thông qua các kênh Website, Shopee, TikTok Shop và Lazada. Dữ liệu hiện đang nằm rải rác ở nhiều hệ thống phần mềm khác nhau khiến báo cáo tồn kho và doanh thu thường xuyên bị sai lệch. Bạn được giao nhiệm vụ thiết kế mô hình dữ liệu chuẩn Star Schema phục vụ hệ thống BI của Coolmate, đồng thời kiểm tra và nhận diện 5 nhóm vấn đề chất lượng dữ liệu phổ biến.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Coolmate D2C E-commerce để phục vụ phiên thực hành:

| Mã Đơn Hàng | Ngày Đặt Hàng | Mã Khách Hàng | Tên Sản Phẩm | Mã SKU | Kênh Bán | Số Lượng | Đơn Giá (VNĐ) | Thành Tiền (VNĐ) | Trạng Thái Đơn |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CM1001 | 15/10/2024 | CUST089 | Áo Thun Compact Cotton | CM-AT-01 | Website | 2 | 199.000 | 398.000 | Hoàn tất |
| CM1002 | 15/10/2024 | CUST104 | Quần Lót Nam Bamboo | CM-QL-02 | Shopee | 5 | 79.000 | 395.000 | Hoàn tất |
| CM1003 | NULL | CUST215 | Áo Sơ Mi Nam Dài Tay | CM-SM-05 | TikTok Shop | 1 | 349.000 | 349.000 | Đang giao |
| CM1004 | 16/10/2024 | CUST089 | Tất Cổ Ngắn Cotton | CM-TAT-01 | Website | 3 | 29.000 | 87.000 | Hoàn tất |
| CM1002 | 15/10/2024 | CUST104 | Quần Lót Nam Bamboo | CM-QL-02 | Shopee | 5 | 79.000 | 395.000 | Trùng lặp (Duplicate) |
| CM1005 | 16/10/2024 | CUST999 | Áo Khoác Gió Nam Daily | NULL | Lazada | -1 | 450.000 | -450.000 | Giá trị âm (Invalid) |
| CM1006 | 32/10/2024 | CUST302 | Quần Short Thể Thao | CM-QS-03 | Website | 2 | 189.000 | 378.000 | Sai định dạng ngày |
| CM1007 | 17/10/2024 | CUST412 | Áo Polo Nam Cafe | CM-PO-04 | Shopee | 100 | 299.000 | 29.900.000 | Đơn vị dị biệt (Outlier) |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Phân loại dữ liệu thành Bảng Sự kiện (Fact Table) và các Bảng Chiều (Dimension Tables) theo mô hình Star Schema: Fact_Sales kết nối với Dim_Customer, Dim_Product, Dim_Date, Dim_Channel.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Xác định rõ khái niệm Grain (độ chi tiết dữ liệu) của Bảng Sự kiện Fact_Sales: Mỗi dòng trong bảng đại diện chính xác cho điều gì (Một đơn hàng, một sản phẩm trong đơn, hay một lần giao dịch)?
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Rà soát tập dữ liệu mẫu và phát hiện chính xác 5 loại lỗi chất lượng dữ liệu: Dữ liệu bị thiếu (Missing), Dữ liệu bị lặp (Duplicate), Dữ liệu không hợp lệ (Invalid), Dữ liệu không nhất quán (Inconsistent) và Dữ liệu ngoại lai (Outlier).
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Xây dựng Bảng kiểm soát chất lượng dữ liệu (Data Quality Checklist) kèm theo các quy tắc kiểm tra tự động (Business Rules) để ngăn chặn dữ liệu rác đi vào kho dữ liệu.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Sơ đồ mô hình Star Schema hoàn chỉnh + Bản mô tả Grain và khóa kết nối + Báo cáo phát hiện 5 lỗi chất lượng dữ liệu + Bảng Data Quality Checklist.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S04_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Coolmate D2C E-commerce: 15 Điểm.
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

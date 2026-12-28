# BÀI THỰC HÀNH: SESSION 13: THỰC HÀNH XÂY DỰNG DASHBOARD BẰNG LARK BASE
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

Để đáp ứng nhu cầu quản trị di động và cộng tác thời gian thực của Đội ngũ Giám sát Vùng (Area Sales Managers), Pharmacity quyết định chuyển đổi một phần dữ liệu vận hành nhà thuốc lên nền tảng đám mây Lark Base. Với vai trò Chuyên viên Chuyển đổi số BI, bạn được giao nhiệm vụ thiết lập cơ sở dữ liệu quan hệ gồm 2 bảng (Bảng Chi Nhánh Nhà Thuốc và Bảng Nhật Ký Bán Hàng Hằng Ngày), liên kết trường dữ liệu One-to-Many và cấu hình Bảng điều khiển trực quan (Dashboard View) trên Lark Base.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Pharmacity Việt Nam để phục vụ phiên thực hành:

| Mã Đơn | Ngày | Mã Nhà Thuốc | Tên Dược Sĩ Trực | Nhóm Bệnh Lý | Doanh Số Đơn (VNĐ) | Thời Gian Tư Vấn (Phút) | Mức Hài Lòng Khách (1-5) |
| :--- | :--- | :--- | :--- | :--- |
| RX-101 | 2024-06-10 | PMC-HCM01 | Dược sĩ Lan | Tiêu Hóa | 185.000 | 4.5 | 5 |
| RX-102 | 2024-06-10 | PMC-HCM01 | Dược sĩ Tuấn | Tim Mạch | 450.000 | 8.0 | 5 |
| RX-103 | 2024-06-10 | PMC-HCM02 | Dược sĩ Mai | Hô Hấp | 120.000 | 3.5 | 4 |
| RX-104 | 2024-06-11 | PMC-HN01 | Dược sĩ Hùng | Da Liễu | 280.000 | 6.0 | 5 |
| RX-105 | 2024-06-11 | PMC-HN02 | Dược sĩ Hương | Cơ Xương Khớp | 620.000 | 10.5 | 4 |
| RX-106 | 2024-06-11 | PMC-HCM03 | Dược sĩ Bình | Tiêu Hóa | 210.000 | 5.0 | 3 |
| RX-107 | 2024-06-12 | PMC-HCM01 | Dược sĩ Lan | Hô Hấp | 150.000 | 4.0 | 5 |
| RX-108 | 2024-06-12 | PMC-HN01 | Dược sĩ Hùng | Tim Mạch | 530.000 | 7.5 | 4 |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Khởi tạo cơ sở dữ liệu Lark Base: Thiết lập 2 bảng dữ liệu liên kết bằng trường Link (Bảng Chi Nhánh và Bảng Nhật Ký Bán Hàng); định dạng chính xác các trường Text, Single Select, Number, Currency và Rating.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Cấu hình Dashboard View trong Lark Base: Thêm các Widget chuyên dụng bao gồm Widget Thẻ số (Metric Card - Tổng doanh thu, Số lượt tư vấn, Điểm CSAT trung bình).
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Thêm Widget Biểu đồ thanh (Bar Chart) so sánh doanh số giữa các nhóm bệnh lý và Widget Biểu đồ phân bổ theo từng dược sĩ phụ trách.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Thiết lập bộ lọc trang (Dashboard Filter) theo Chi nhánh và Thời gian; cấu hình phân quyền xem (Permission) cho Giám đốc vùng và Dược sĩ trưởng.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* Đường dẫn (Link) hoặc ảnh chụp chi tiết cấu hình cơ sở dữ liệu và Dashboard View trên Lark Base đáp ứng đầy đủ yêu cầu quản trị vận hành.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S13_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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

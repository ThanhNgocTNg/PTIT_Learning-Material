# BÀI THỰC HÀNH: SESSION 03: THỰC HÀNH XÁC ĐỊNH VẤN ĐỀ VÀ XÂY DỰNG KPI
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

Tiếp tục dự án tư vấn quản trị cho Phúc Long Coffee & Tea, Ban Lãnh đạo quyết định phê duyệt chủ trương triển khai hệ thống Business Intelligence toàn diện. Với vai trò là Chuyên viên Trưởng dự án BI (Lead BI Specialist), bạn có nhiệm vụ chuyển đổi bài toán kinh doanh ở Session 02 thành một Hồ sơ Yêu cầu Nghiệp vụ BI chính thức (BI Requirement Brief). Tài liệu này là cơ sở ký kết giữa Khối Vận hành Kinh doanh và Khối Công nghệ Thông tin để xây dựng kho dữ liệu và bảng điều khiển báo cáo.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Phúc Long Coffee & Tea để phục vụ phiên thực hành:

| Hạng Mục Đo Lường | Chỉ Tiêu Giao (Target) | Thực Hiện Kỳ Này (Actual) | Kỳ Trước (Last Period) | Độ Lệch Tuyệt Đối | Tỷ Lệ Đạt Kế Hoạch (%) | Trạng Thái Đánh Giá |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Tổng Doanh Thu Toàn Chuỗi (Tỷ VNĐ) | 100.0 | 85.0 | 95.0 | -15.0 | 85.0% | Cảnh báo đỏ |
| Tổng Lượt Giao Dịch (Triệu Lượt) | 1.60 | 1.45 | 1.55 | -0.15 | 90.6% | Cảnh báo vàng |
| Giá Trị Đơn Trung Bình AOV (VNĐ) | 62.500 | 58.600 | 61.300 | -3.900 | 93.8% | Cảnh báo vàng |
| Tỷ Lệ Khách Hàng Quay Lại (%) | 40.0% | 32.5% | 38.0% | -7.5% | 81.3% | Cảnh báo đỏ |
| Số Món Trung Bình Trên Đơn (Món) | 1.85 | 1.55 | 1.78 | -0.30 | 83.8% | Cảnh báo đỏ |
| Thời Gian Chờ Phục Vụ Trung Bình (Phút) | 4.5 | 6.8 | 4.8 | +2.3 | 66.2% | Cảnh báo đỏ |
| Đánh Giá Hài Lòng Khách CSAT (1-5) | 4.5 | 3.8 | 4.3 | -0.7 | 84.4% | Cảnh báo vàng |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Xác định rõ chân dung Stakeholders thụ hưởng báo cáo BI: Tổng Giám đốc (CEO), Giám đốc Vận hành (COO), Giám đốc Tiếp thị (CMO) và Cửa hàng trưởng (Store Manager). Nêu rõ nhu cầu thông tin và tần suất sử dụng của từng đối tượng.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Chuẩn hóa định nghĩa toán học và công thức tính toán tường minh cho từng chỉ số KPI trong hệ thống đo lường của Phúc Long, quy định rõ đơn vị tính, tần suất đo lường và nguồn dữ liệu trích xuất.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Thiết lập hệ thống ngưỡng quản trị (Threshold): Ngưỡng Đạt (Xanh lá), Ngưỡng Cảnh báo cần theo dõi (Vàng), Ngưỡng Báo động can thiệp khẩn cấp (Đỏ) cho 7 chỉ số kinh doanh then chốt.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Hoàn thiện và đóng gói tài liệu BI Requirement Brief theo biểu mẫu quản trị doanh nghiệp chuẩn mực, sẵn sàng trình bày trước Ban Dự án Công nghệ.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Hồ sơ BI Requirement Brief hoàn chỉnh (gồm Bảng ma trận Stakeholder, Từ điển chỉ số KPI Dictionary, Bảng phân ngưỡng Threshold và Quy trình khai thác dữ liệu).
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S03_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
